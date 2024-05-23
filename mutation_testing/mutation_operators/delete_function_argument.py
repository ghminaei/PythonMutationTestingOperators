import ast
import types
import inspect
from copy import deepcopy

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus, HookName
from mutation_testing.mutation_exceptions import OperatorIsDynamicError, OperatorMutateError


class DeleteFunctionArgument(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=False,
            dynamic_analysis=True,
            hook_name=HookName.POST_CALL,
            node_type=ast.Call,
        )

    @staticmethod
    def _is_dynamic_pattern(dynamic_data):
        """
        param: means name of the parameter
        arg: means the argument passed to the function (values)
        """
        try:
            call = dynamic_data.get("call", None)
            pos_args = dynamic_data.get('pos_args', [])
            kw_args = dynamic_data.get('kw_args', {})

            if isinstance(call, types.BuiltinFunctionType):
                return PatternStatus.NOT_FOUND, None

            args, varargs, varkw, defaults, _, _, _ = inspect.getfullargspec(call)
            non_default_params = args[:-len(defaults)] if defaults else args
            default_params = args[-len(defaults):] if defaults else []
            kw_args_names = list(kw_args.keys())
            is_method = inspect.ismethod(call)
            is_class = inspect.isclass(call)

            if is_method or is_class:
                non_default_params = non_default_params[1:]

            if not (defaults or varkw or varargs):
                return PatternStatus.NOT_FOUND, None

            if len(pos_args) > len(non_default_params):
                if varargs:
                    candidate_index = len(non_default_params)
                else:
                    candidate_index = len(pos_args) - 1
                return PatternStatus.DYNAMIC, {'candidate_index': candidate_index}

            if provided_default_kwargs := [i for i in kw_args_names if i in default_params]:
                return PatternStatus.DYNAMIC, {'candidate_kw': provided_default_kwargs[0]}

            if varkw and (arbitrary_kwargs := [i for i in kw_args_names if i not in args]):
                return PatternStatus.DYNAMIC, {'candidate_kw': arbitrary_kwargs[0]}

            return PatternStatus.NOT_FOUND, None
        except ValueError as ve:
            if 'no signature found for builtin' in str(ve):
                return PatternStatus.NOT_FOUND, None
            raise OperatorIsDynamicError(ve, DeleteFunctionArgument, dynamic_data)
        except Exception as e:
            raise OperatorIsDynamicError(e, DeleteFunctionArgument, dynamic_data)

    @staticmethod
    def mutate(node: ast.Call, **kwargs):
        mutated_node: ast.Call = deepcopy(node)
        pattern_data = kwargs.get("pattern_data", None)
        if pattern_data is None:
            raise OperatorMutateError("No additional data found", DeleteFunctionArgument, node)
        dynamic_data = pattern_data.dynamic_data
        if (candidate_index := dynamic_data.get('candidate_index', None)) is not None:
            mutated_node.args.pop(candidate_index)
            return mutated_node
        elif candidate_kw := dynamic_data.get('candidate_kw', None):
            for i, arg in enumerate(mutated_node.keywords):
                if arg.arg == candidate_kw:
                    mutated_node.keywords.pop(i)
                    return mutated_node
        else:
            raise OperatorMutateError("No candidate index or keyword found", DeleteFunctionArgument, node)

        raise OperatorMutateError("No candidate index or keyword found", DeleteFunctionArgument, node)