# Generated from ConfLang.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .ConfLangParser import ConfLangParser
else:
    from ConfLangParser import ConfLangParser

# This class defines a complete listener for a parse tree produced by ConfLangParser.
class ConfLangListener(ParseTreeListener):

    # Enter a parse tree produced by ConfLangParser#program.
    def enterProgram(self, ctx:ConfLangParser.ProgramContext):
        pass

    # Exit a parse tree produced by ConfLangParser#program.
    def exitProgram(self, ctx:ConfLangParser.ProgramContext):
        pass


    # Enter a parse tree produced by ConfLangParser#statement.
    def enterStatement(self, ctx:ConfLangParser.StatementContext):
        pass

    # Exit a parse tree produced by ConfLangParser#statement.
    def exitStatement(self, ctx:ConfLangParser.StatementContext):
        pass


    # Enter a parse tree produced by ConfLangParser#constDecl.
    def enterConstDecl(self, ctx:ConfLangParser.ConstDeclContext):
        pass

    # Exit a parse tree produced by ConfLangParser#constDecl.
    def exitConstDecl(self, ctx:ConfLangParser.ConstDeclContext):
        pass


    # Enter a parse tree produced by ConfLangParser#evalExpr.
    def enterEvalExpr(self, ctx:ConfLangParser.EvalExprContext):
        pass

    # Exit a parse tree produced by ConfLangParser#evalExpr.
    def exitEvalExpr(self, ctx:ConfLangParser.EvalExprContext):
        pass


    # Enter a parse tree produced by ConfLangParser#value.
    def enterValue(self, ctx:ConfLangParser.ValueContext):
        pass

    # Exit a parse tree produced by ConfLangParser#value.
    def exitValue(self, ctx:ConfLangParser.ValueContext):
        pass


    # Enter a parse tree produced by ConfLangParser#array.
    def enterArray(self, ctx:ConfLangParser.ArrayContext):
        pass

    # Exit a parse tree produced by ConfLangParser#array.
    def exitArray(self, ctx:ConfLangParser.ArrayContext):
        pass


    # Enter a parse tree produced by ConfLangParser#dict.
    def enterDict(self, ctx:ConfLangParser.DictContext):
        pass

    # Exit a parse tree produced by ConfLangParser#dict.
    def exitDict(self, ctx:ConfLangParser.DictContext):
        pass


    # Enter a parse tree produced by ConfLangParser#pair.
    def enterPair(self, ctx:ConfLangParser.PairContext):
        pass

    # Exit a parse tree produced by ConfLangParser#pair.
    def exitPair(self, ctx:ConfLangParser.PairContext):
        pass


    # Enter a parse tree produced by ConfLangParser#VarRef.
    def enterVarRef(self, ctx:ConfLangParser.VarRefContext):
        pass

    # Exit a parse tree produced by ConfLangParser#VarRef.
    def exitVarRef(self, ctx:ConfLangParser.VarRefContext):
        pass


    # Enter a parse tree produced by ConfLangParser#NumberLit.
    def enterNumberLit(self, ctx:ConfLangParser.NumberLitContext):
        pass

    # Exit a parse tree produced by ConfLangParser#NumberLit.
    def exitNumberLit(self, ctx:ConfLangParser.NumberLitContext):
        pass


    # Enter a parse tree produced by ConfLangParser#MaxFunc.
    def enterMaxFunc(self, ctx:ConfLangParser.MaxFuncContext):
        pass

    # Exit a parse tree produced by ConfLangParser#MaxFunc.
    def exitMaxFunc(self, ctx:ConfLangParser.MaxFuncContext):
        pass


    # Enter a parse tree produced by ConfLangParser#MathExpr.
    def enterMathExpr(self, ctx:ConfLangParser.MathExprContext):
        pass

    # Exit a parse tree produced by ConfLangParser#MathExpr.
    def exitMathExpr(self, ctx:ConfLangParser.MathExprContext):
        pass



del ConfLangParser