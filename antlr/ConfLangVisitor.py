# Generated from ConfLang.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .ConfLangParser import ConfLangParser
else:
    from ConfLangParser import ConfLangParser

# This class defines a complete generic visitor for a parse tree produced by ConfLangParser.

class ConfLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ConfLangParser#program.
    def visitProgram(self, ctx:ConfLangParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#statement.
    def visitStatement(self, ctx:ConfLangParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#constDecl.
    def visitConstDecl(self, ctx:ConfLangParser.ConstDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#evalExpr.
    def visitEvalExpr(self, ctx:ConfLangParser.EvalExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#value.
    def visitValue(self, ctx:ConfLangParser.ValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#array.
    def visitArray(self, ctx:ConfLangParser.ArrayContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#dict.
    def visitDict(self, ctx:ConfLangParser.DictContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#pair.
    def visitPair(self, ctx:ConfLangParser.PairContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#VarRef.
    def visitVarRef(self, ctx:ConfLangParser.VarRefContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#NumberLit.
    def visitNumberLit(self, ctx:ConfLangParser.NumberLitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#MaxFunc.
    def visitMaxFunc(self, ctx:ConfLangParser.MaxFuncContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ConfLangParser#MathExpr.
    def visitMathExpr(self, ctx:ConfLangParser.MathExprContext):
        return self.visitChildren(ctx)



del ConfLangParser