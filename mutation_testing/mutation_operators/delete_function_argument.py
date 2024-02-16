import ast

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus, HookName


class DeleteFunctionArgument(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=False,
            dynamic_analysis=True,
            hook_name=HookName.POST_CALL,
            node_type=ast.Call,
        )

    @staticmethod
    def is_pattern(data):
        return DeleteFunctionArgument._is_dynamic_pattern(data)

    @staticmethod
    def _is_dynamic_pattern(dynamic_data):
        call = dynamic_data.get("call", None)
        arguments = getattr(call, 'args', None)
        if arguments:
            for arg in arguments:
                if arg.arg is not None and arg.arg != "self":
                    if arg.default is not None or arg.arg == "**kwargs":
                        return PatternStatus.DYNAMIC  # todo: check if this is correct
        return PatternStatus.NOT_FOUND

    @staticmethod
    def mutate(node):
        # delete the argument that has default value
        for i, arg in enumerate(node.args):
            if arg.arg is not None and arg.arg != "self" and arg.default is not None:
                del node.args[i]
                return node
        return node
