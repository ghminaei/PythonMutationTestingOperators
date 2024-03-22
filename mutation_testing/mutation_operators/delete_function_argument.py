import ast
import inspect

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus, HookName
from mutation_testing.mutation_exceptions import OperatorIsDynamicError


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
            args, varargs, varkw, defaults, _, _, _ = inspect.getfullargspec(call)
            non_default_params = args[:-len(defaults)] if defaults else args
            default_params = args[-len(defaults):] if defaults else []
            kw_args_names = list(kw_args.keys())
            is_method = inspect.ismethod(call)
            is_class = inspect.isclass(call)

            if is_method or is_class:
                non_default_params = non_default_params[1:]
            if defaults or varargs:
                if (len(pos_args) > len(non_default_params)) or any([i in default_params for i in kw_args_names]):
                    return PatternStatus.DYNAMIC
            if varkw:
                if any([i not in non_default_params for i in kw_args_names]):
                    return PatternStatus.DYNAMIC
            return PatternStatus.NOT_FOUND
        except ValueError as ve:
            if 'no signature found for builtin' in str(ve):
                return PatternStatus.NOT_FOUND
            raise OperatorIsDynamicError(ve, DeleteFunctionArgument, dynamic_data)
        except Exception as e:
            raise OperatorIsDynamicError(e, DeleteFunctionArgument, dynamic_data)

    @staticmethod
    def mutate(node, **kwargs):
        # delete the argument that has default value
        for i, arg in enumerate(node.args):  # FIXME
            if arg.arg is not None and arg.arg != "self" and arg.default is not None:
                del node.args[i]
                return node
        return node
