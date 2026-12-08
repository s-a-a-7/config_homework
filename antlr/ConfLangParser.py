# Generated from ConfLang.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,19,93,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,1,0,5,0,20,8,0,10,0,12,0,23,9,0,1,0,1,0,1,1,1,
        1,3,1,29,8,1,1,2,1,2,1,2,1,2,1,2,1,2,1,3,1,3,1,3,1,3,1,4,1,4,1,4,
        3,4,44,8,4,1,5,1,5,1,5,1,5,5,5,50,8,5,10,5,12,5,53,9,5,3,5,55,8,
        5,1,5,1,5,1,6,1,6,1,6,1,6,5,6,63,8,6,10,6,12,6,66,9,6,1,6,1,6,1,
        7,1,7,1,7,1,7,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,83,8,8,1,8,
        1,8,1,8,5,8,88,8,8,10,8,12,8,91,9,8,1,8,0,1,16,9,0,2,4,6,8,10,12,
        14,16,0,1,1,0,11,13,93,0,21,1,0,0,0,2,28,1,0,0,0,4,30,1,0,0,0,6,
        36,1,0,0,0,8,43,1,0,0,0,10,45,1,0,0,0,12,58,1,0,0,0,14,69,1,0,0,
        0,16,82,1,0,0,0,18,20,3,2,1,0,19,18,1,0,0,0,20,23,1,0,0,0,21,19,
        1,0,0,0,21,22,1,0,0,0,22,24,1,0,0,0,23,21,1,0,0,0,24,25,5,0,0,1,
        25,1,1,0,0,0,26,29,3,4,2,0,27,29,3,6,3,0,28,26,1,0,0,0,28,27,1,0,
        0,0,29,3,1,0,0,0,30,31,5,1,0,0,31,32,5,18,0,0,32,33,5,2,0,0,33,34,
        3,8,4,0,34,35,5,3,0,0,35,5,1,0,0,0,36,37,5,4,0,0,37,38,3,16,8,0,
        38,39,5,5,0,0,39,7,1,0,0,0,40,44,5,17,0,0,41,44,3,10,5,0,42,44,3,
        12,6,0,43,40,1,0,0,0,43,41,1,0,0,0,43,42,1,0,0,0,44,9,1,0,0,0,45,
        54,5,6,0,0,46,51,3,8,4,0,47,48,5,7,0,0,48,50,3,8,4,0,49,47,1,0,0,
        0,50,53,1,0,0,0,51,49,1,0,0,0,51,52,1,0,0,0,52,55,1,0,0,0,53,51,
        1,0,0,0,54,46,1,0,0,0,54,55,1,0,0,0,55,56,1,0,0,0,56,57,5,8,0,0,
        57,11,1,0,0,0,58,64,5,9,0,0,59,60,3,14,7,0,60,61,5,3,0,0,61,63,1,
        0,0,0,62,59,1,0,0,0,63,66,1,0,0,0,64,62,1,0,0,0,64,65,1,0,0,0,65,
        67,1,0,0,0,66,64,1,0,0,0,67,68,5,10,0,0,68,13,1,0,0,0,69,70,5,18,
        0,0,70,71,5,2,0,0,71,72,3,8,4,0,72,15,1,0,0,0,73,74,6,8,-1,0,74,
        75,5,14,0,0,75,76,3,16,8,0,76,77,5,7,0,0,77,78,3,16,8,0,78,79,5,
        8,0,0,79,83,1,0,0,0,80,83,5,18,0,0,81,83,5,17,0,0,82,73,1,0,0,0,
        82,80,1,0,0,0,82,81,1,0,0,0,83,89,1,0,0,0,84,85,10,4,0,0,85,86,7,
        0,0,0,86,88,3,16,8,5,87,84,1,0,0,0,88,91,1,0,0,0,89,87,1,0,0,0,89,
        90,1,0,0,0,90,17,1,0,0,0,91,89,1,0,0,0,8,21,28,43,51,54,64,82,89
    ]

class ConfLangParser ( Parser ):

    grammarFileName = "ConfLang.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'global'", "'='", "';'", "'?['", "']'", 
                     "'array('", "','", "')'", "'@{'", "'}'", "'+'", "'-'", 
                     "'*'", "'max('" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "COMMENT", 
                      "MULTILINE_COMMENT", "NUMBER", "ID", "WS" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_constDecl = 2
    RULE_evalExpr = 3
    RULE_value = 4
    RULE_array = 5
    RULE_dict = 6
    RULE_pair = 7
    RULE_expression = 8

    ruleNames =  [ "program", "statement", "constDecl", "evalExpr", "value", 
                   "array", "dict", "pair", "expression" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    COMMENT=15
    MULTILINE_COMMENT=16
    NUMBER=17
    ID=18
    WS=19

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(ConfLangParser.EOF, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ConfLangParser.StatementContext)
            else:
                return self.getTypedRuleContext(ConfLangParser.StatementContext,i)


        def getRuleIndex(self):
            return ConfLangParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = ConfLangParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 21
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==1 or _la==4:
                self.state = 18
                self.statement()
                self.state = 23
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 24
            self.match(ConfLangParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def constDecl(self):
            return self.getTypedRuleContext(ConfLangParser.ConstDeclContext,0)


        def evalExpr(self):
            return self.getTypedRuleContext(ConfLangParser.EvalExprContext,0)


        def getRuleIndex(self):
            return ConfLangParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = ConfLangParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 28
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 26
                self.constDecl()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 27
                self.evalExpr()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(ConfLangParser.ID, 0)

        def value(self):
            return self.getTypedRuleContext(ConfLangParser.ValueContext,0)


        def getRuleIndex(self):
            return ConfLangParser.RULE_constDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConstDecl" ):
                listener.enterConstDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConstDecl" ):
                listener.exitConstDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConstDecl" ):
                return visitor.visitConstDecl(self)
            else:
                return visitor.visitChildren(self)




    def constDecl(self):

        localctx = ConfLangParser.ConstDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_constDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 30
            self.match(ConfLangParser.T__0)
            self.state = 31
            self.match(ConfLangParser.ID)
            self.state = 32
            self.match(ConfLangParser.T__1)
            self.state = 33
            self.value()
            self.state = 34
            self.match(ConfLangParser.T__2)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EvalExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(ConfLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return ConfLangParser.RULE_evalExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEvalExpr" ):
                listener.enterEvalExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEvalExpr" ):
                listener.exitEvalExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEvalExpr" ):
                return visitor.visitEvalExpr(self)
            else:
                return visitor.visitChildren(self)




    def evalExpr(self):

        localctx = ConfLangParser.EvalExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_evalExpr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 36
            self.match(ConfLangParser.T__3)
            self.state = 37
            self.expression(0)
            self.state = 38
            self.match(ConfLangParser.T__4)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(ConfLangParser.NUMBER, 0)

        def array(self):
            return self.getTypedRuleContext(ConfLangParser.ArrayContext,0)


        def dict_(self):
            return self.getTypedRuleContext(ConfLangParser.DictContext,0)


        def getRuleIndex(self):
            return ConfLangParser.RULE_value

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValue" ):
                listener.enterValue(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValue" ):
                listener.exitValue(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValue" ):
                return visitor.visitValue(self)
            else:
                return visitor.visitChildren(self)




    def value(self):

        localctx = ConfLangParser.ValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_value)
        try:
            self.state = 43
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [17]:
                self.enterOuterAlt(localctx, 1)
                self.state = 40
                self.match(ConfLangParser.NUMBER)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 2)
                self.state = 41
                self.array()
                pass
            elif token in [9]:
                self.enterOuterAlt(localctx, 3)
                self.state = 42
                self.dict_()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def value(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ConfLangParser.ValueContext)
            else:
                return self.getTypedRuleContext(ConfLangParser.ValueContext,i)


        def getRuleIndex(self):
            return ConfLangParser.RULE_array

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArray" ):
                listener.enterArray(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArray" ):
                listener.exitArray(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArray" ):
                return visitor.visitArray(self)
            else:
                return visitor.visitChildren(self)




    def array(self):

        localctx = ConfLangParser.ArrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_array)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 45
            self.match(ConfLangParser.T__5)
            self.state = 54
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 131648) != 0):
                self.state = 46
                self.value()
                self.state = 51
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==7:
                    self.state = 47
                    self.match(ConfLangParser.T__6)
                    self.state = 48
                    self.value()
                    self.state = 53
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 56
            self.match(ConfLangParser.T__7)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DictContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def pair(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ConfLangParser.PairContext)
            else:
                return self.getTypedRuleContext(ConfLangParser.PairContext,i)


        def getRuleIndex(self):
            return ConfLangParser.RULE_dict

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDict" ):
                listener.enterDict(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDict" ):
                listener.exitDict(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDict" ):
                return visitor.visitDict(self)
            else:
                return visitor.visitChildren(self)




    def dict_(self):

        localctx = ConfLangParser.DictContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_dict)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.match(ConfLangParser.T__8)
            self.state = 64
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==18:
                self.state = 59
                self.pair()
                self.state = 60
                self.match(ConfLangParser.T__2)
                self.state = 66
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 67
            self.match(ConfLangParser.T__9)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PairContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(ConfLangParser.ID, 0)

        def value(self):
            return self.getTypedRuleContext(ConfLangParser.ValueContext,0)


        def getRuleIndex(self):
            return ConfLangParser.RULE_pair

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPair" ):
                listener.enterPair(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPair" ):
                listener.exitPair(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPair" ):
                return visitor.visitPair(self)
            else:
                return visitor.visitChildren(self)




    def pair(self):

        localctx = ConfLangParser.PairContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_pair)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 69
            self.match(ConfLangParser.ID)
            self.state = 70
            self.match(ConfLangParser.T__1)
            self.state = 71
            self.value()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return ConfLangParser.RULE_expression

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class VarRefContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ConfLangParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(ConfLangParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarRef" ):
                listener.enterVarRef(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarRef" ):
                listener.exitVarRef(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarRef" ):
                return visitor.visitVarRef(self)
            else:
                return visitor.visitChildren(self)


    class NumberLitContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ConfLangParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUMBER(self):
            return self.getToken(ConfLangParser.NUMBER, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNumberLit" ):
                listener.enterNumberLit(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNumberLit" ):
                listener.exitNumberLit(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumberLit" ):
                return visitor.visitNumberLit(self)
            else:
                return visitor.visitChildren(self)


    class MaxFuncContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ConfLangParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ConfLangParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ConfLangParser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMaxFunc" ):
                listener.enterMaxFunc(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMaxFunc" ):
                listener.exitMaxFunc(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMaxFunc" ):
                return visitor.visitMaxFunc(self)
            else:
                return visitor.visitChildren(self)


    class MathExprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ConfLangParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ConfLangParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ConfLangParser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMathExpr" ):
                listener.enterMathExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMathExpr" ):
                listener.exitMathExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMathExpr" ):
                return visitor.visitMathExpr(self)
            else:
                return visitor.visitChildren(self)



    def expression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = ConfLangParser.ExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 16
        self.enterRecursionRule(localctx, 16, self.RULE_expression, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 82
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [14]:
                localctx = ConfLangParser.MaxFuncContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 74
                self.match(ConfLangParser.T__13)
                self.state = 75
                self.expression(0)
                self.state = 76
                self.match(ConfLangParser.T__6)
                self.state = 77
                self.expression(0)
                self.state = 78
                self.match(ConfLangParser.T__7)
                pass
            elif token in [18]:
                localctx = ConfLangParser.VarRefContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 80
                self.match(ConfLangParser.ID)
                pass
            elif token in [17]:
                localctx = ConfLangParser.NumberLitContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 81
                self.match(ConfLangParser.NUMBER)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 89
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,7,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = ConfLangParser.MathExprContext(self, ConfLangParser.ExpressionContext(self, _parentctx, _parentState))
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                    self.state = 84
                    if not self.precpred(self._ctx, 4):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                    self.state = 85
                    localctx.op = self._input.LT(1)
                    _la = self._input.LA(1)
                    if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 14336) != 0)):
                        localctx.op = self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 86
                    self.expression(5) 
                self.state = 91
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,7,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[8] = self.expression_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expression_sempred(self, localctx:ExpressionContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 4)
         




