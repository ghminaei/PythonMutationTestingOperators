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
    def _is_dynamic_pattern(dynamic_data):
        print("*" * 30)
        print("\t\tDynamic data: ", dynamic_data)
        call = dynamic_data.get("call", None)
        print("\t\tCall: ", call)
        pos_args = getattr(call, 'pos_args', [])
        print("\t\tPos args: ", pos_args)
        kw_args = getattr(call, 'kw_args', [])
        print("\t\tKw args: ", kw_args)

        if not (pos_args and kw_args):
            return PatternStatus.NOT_FOUND
        if pos_args:
            pass
        if kw_args:
            pass
        # FIXME
        #     if arg.arg is not None and arg.arg != "self":
        #         if arg.default is not None or arg.arg == "**kwargs":
        #             print("*" * 30)
        #             return PatternStatus.DYNAMIC  # todo: check if this is correct
        # print("*" * 30)

    @staticmethod
    def mutate(node):
        # delete the argument that has default value
        for i, arg in enumerate(node.args):
            if arg.arg is not None and arg.arg != "self" and arg.default is not None:
                del node.args[i]
                return node
        return node
