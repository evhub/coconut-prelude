#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97b4ab8f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Python/Common/ParserUtils.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Python.Common.ParserUtils: what the parsers of Python 2 and 3 share:
most of their grammars' rules, for Text.Happy, and what makes trees from the
parts of a rule. A rule's action is given tokens whole, since they know where
they are, except for those in quotes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.Python.Common.AST")  # NOQA (most of it is used)  #11 (line in Coconut source)
from prelude.Language.Python.Common.AST import *  # NOQA (most of it is used)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of it is used)  #11 (line in Coconut source)
from prelude.Language.Python.Common.LexerUtils import Lexer  #12 (line in Coconut source)
from prelude.Language.Python.Common.LexerUtils import lexemes  #12 (line in Coconut source)
from prelude.Language.Python.Common.ParseError import ParseError  #13 (line in Coconut source)
from prelude.Language.Python.Common.ParseError import StrError  #13 (line in Coconut source)
from prelude.Language.Python.Common.ParseError import UnexpectedToken  #13 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import prettyText  #18 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import SpanEmpty  #19 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import SrcSpan  #19 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import getSpan  #19 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import spanning  #19 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.Python.Common.Token")  # NOQA (all of them are used)  #25 (line in Coconut source)
from prelude.Language.Python.Common.Token import *  # NOQA (all of them are used)  #25 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of them are used)  #25 (line in Coconut source)
from prelude.Text.Happy import Parser  #26 (line in Coconut source)
from prelude.Text.Happy import Rules  #26 (line in Coconut source)
from prelude.Text.Happy import happy  #26 (line in Coconut source)


class _Problem(Exception):  #29 (line in Coconut source)
    """Ends the parser, when something is wrong."""  #30 (line in Coconut source)
    problem: ParseError  #31 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #31 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)

def _raise(problem: ParseError) -> T.Any:  #34 (line in Coconut source)
    raise _Problem(problem)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #34 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def spanError(x: T.Any, message: str) -> T.Any:  #38 (line in Coconut source)
    """
    spanError :: Span a => a -> String -> P b
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(_raise)(StrError(f"{prettyText(getSpan(x))} {message}"))  #42 (line in Coconut source)


#: What each token is called in the grammars: keywords as they are, and the
#: rest as in Python's own token module.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanError)  #38 (line in Coconut source)


_NAMES: T.Mapping[type, str] = {  #47 (line in Coconut source)
    NewlineToken: "NEWLINE", IndentToken: "INDENT", DedentToken: "DEDENT",  #48 (line in Coconut source)
    IdentifierToken: "NAME", IntegerToken: "INTEGER", LongIntegerToken: "LONGINTEGER",  #49 (line in Coconut source)
    FloatToken: "FLOAT", ImaginaryToken: "IMAGINARY", StringToken: "STRING",  #50 (line in Coconut source)
    ByteStringToken: "BYTESTRING", UnicodeStringToken: "UNICODESTRING",  #51 (line in Coconut source)
    AndToken: "and", AsToken: "as", AssertToken: "assert", AsyncToken: "async",  #52 (line in Coconut source)
    AwaitToken: "await", BreakToken: "break", ClassToken: "class",  #53 (line in Coconut source)
    ContinueToken: "continue", DefToken: "def", DeleteToken: "del", ElifToken: "elif",  #54 (line in Coconut source)
    ElseToken: "else", ExceptToken: "except", ExecToken: "exec", FalseToken: "False",  #55 (line in Coconut source)
    FinallyToken: "finally", ForToken: "for", FromToken: "from", GlobalToken: "global",  #56 (line in Coconut source)
    IfToken: "if", ImportToken: "import", InToken: "in", IsToken: "is",  #57 (line in Coconut source)
    LambdaToken: "lambda", NoneToken: "None", NonLocalToken: "nonlocal", NotToken: "not",  #58 (line in Coconut source)
    OrToken: "or", PassToken: "pass", PrintToken: "print", RaiseToken: "raise",  #59 (line in Coconut source)
    ReturnToken: "return", TrueToken: "True", TryToken: "try", WhileToken: "while",  #60 (line in Coconut source)
    WithToken: "with", YieldToken: "yield",  #61 (line in Coconut source)
    LeftRoundBracketToken: "LPAR", RightRoundBracketToken: "RPAR",  #62 (line in Coconut source)
    LeftSquareBracketToken: "LSQB", RightSquareBracketToken: "RSQB",  #63 (line in Coconut source)
    LeftBraceToken: "LBRACE", RightBraceToken: "RBRACE", ColonToken: "COLON",  #64 (line in Coconut source)
    CommaToken: "COMMA",  #65 (line in Coconut source)
    SemiColonToken: "SEMI",  #66 (line in Coconut source)
    DotToken: "DOT",  #67 (line in Coconut source)
    EllipsisToken: "ELLIPSIS",  #68 (line in Coconut source)
    RightArrowToken: "RARROW", AtToken: "AT", AssignToken: "EQUAL", PlusToken: "PLUS",  #69 (line in Coconut source)
    MinusToken: "MINUS",  #70 (line in Coconut source)
    MultToken: "STAR",  #71 (line in Coconut source)
    DivToken: "SLASH",  #72 (line in Coconut source)
    FloorDivToken: "DOUBLESLASH",  #73 (line in Coconut source)
    ModuloToken: "PERCENT", ExponentToken: "DOUBLESTAR", BinaryOrToken: "VBAR",  #74 (line in Coconut source)
    BinaryAndToken: "AMPER", XorToken: "CIRCUMFLEX", TildeToken: "TILDE",  #75 (line in Coconut source)
    ShiftLeftToken: "LEFTSHIFT", ShiftRightToken: "RIGHTSHIFT", LessThanToken: "LESS",  #76 (line in Coconut source)
    GreaterThanToken: "GREATER", EqualityToken: "EQEQUAL", NotEqualsToken: "NOTEQUAL",  #77 (line in Coconut source)
    NotEqualsV2Token: "NOTEQUALV2", LessThanEqualsToken: "LESSEQUAL",  #78 (line in Coconut source)
    GreaterThanEqualsToken: "GREATEREQUAL", BackQuoteToken: "BACKQUOTE",  #79 (line in Coconut source)
    PlusAssignToken: "PLUSEQUAL",  #80 (line in Coconut source)
    MinusAssignToken: "MINEQUAL",  #81 (line in Coconut source)
    MultAssignToken: "STAREQUAL",  #82 (line in Coconut source)
    DivAssignToken: "SLASHEQUAL", ModAssignToken: "PERCENTEQUAL",  #83 (line in Coconut source)
    PowAssignToken: "DOUBLESTAREQUAL", BinAndAssignToken: "AMPEREQUAL",  #84 (line in Coconut source)
    BinOrAssignToken: "VBAREQUAL", BinXorAssignToken: "CIRCUMFLEXEQUAL",  #85 (line in Coconut source)
    LeftShiftAssignToken: "LEFTSHIFTEQUAL", RightShiftAssignToken: "RIGHTSHIFTEQUAL",  #86 (line in Coconut source)
    FloorDivAssignToken: "DOUBLESLASHEQUAL",  #87 (line in Coconut source)
    MatrixMultAssignToken: "ATEQUAL",  #88 (line in Coconut source)
    WalrusToken: "COLONEQUAL"}  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def makeParser(rules: Rules) -> Parser[T.Any]:  #93 (line in Coconut source)
    """A parser of files, statements, and expressions, from a version's rules."""  #94 (line in Coconut source)
    return _coconut_tail_call_of(happy)(  #95 (line in Coconut source)
        [*_NAMES.values(), "WRONG"],  #96 (line in Coconut source)
        rules,  #97 (line in Coconut source)
        start=["file_input", "single_input", "eval_input"],  #98 (line in Coconut source)
        onError=_unexpected,  #99 (line in Coconut source)
        kinds=(lambda t: (_NAMES.get(type(t), "WRONG"), t)))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeParser)  #93 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _unexpected(rest: _coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])], expected: _coconut.typing.Sequence[str]) -> T.Any:  #104 (line in Coconut source)
        """What's wrong when a token can't be where it is, unless it isn't a token."""  #104 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #107 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ParseError, _coconut.typing.cast(ParseError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 1 and _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_item_0 = rest[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #107 (line in Coconut source)
            problem = _coconut_case_item_0  #107 (line in Coconut source)
            return _raise(problem)  #107 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #108 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 1:  #108 (line in Coconut source)
            token = _coconut_sentinel  #108 (line in Coconut source)
            return _raise(UnexpectedToken(T.cast(Token, token)))  #108 (line in Coconut source)
        return _raise(UnexpectedToken(EOFToken(SpanEmpty())))  #109 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('2 rest, expected', {"rest": '_coconut.typing.Sequence[(_coconut.typing.Union[Token, ParseError])]', "expected": '_coconut.typing.Sequence[str]', "return": 'T.Any'})  #104 (line in Coconut source)
    def _unexpected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """What's wrong when a token can't be where it is, unless it isn't a token."""  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 2:  #107 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #107 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) >= 1) and ((isinstance)(_coconut_match_temp_0[0], ParseError)):  #107 (line in Coconut source)
                    _coconut_match_set_name_problem = _coconut_match_temp_0[0]  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #107 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #107 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([problem `isinstance` ParseError] + _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)

                return _coconut_tail_call_of(_raise)(problem)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 2:  #108 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #108 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #108 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_1[0]  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                token = _coconut_match_set_name_token  #108 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #108 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([token] + _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                return _coconut_tail_call_of(_raise)(UnexpectedToken(T.cast(Token, token)))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)

                return _coconut_tail_call_of(_raise)(UnexpectedToken(EOFToken(SpanEmpty())))  #109 (line in Coconut source)



        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unexpected', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




@_coconut_tco  #112 (line in Coconut source)
def parseWith(  #112 (line in Coconut source)
    lexer: Lexer,  #113 (line in Coconut source)
    parser: Parser[T.Any],  #114 (line in Coconut source)
    start: str,  #115 (line in Coconut source)
    source: str,  #116 (line in Coconut source)
    srcName: str  #117 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[Token]])]:  #118 (line in Coconut source)
    """Parses a source, which can start with any of a parser's rules, and gives its comments too."""  #119 (line in Coconut source)
    found = lexemes(lexer, source, srcName)  #120 (line in Coconut source)
    try:  #121 (line in Coconut source)
        tree = parser.starting(start)(  #122 (line in Coconut source)
            [t for t in found if not ((isinstance)(t, (CommentToken, LineJoinToken)))])  #123 (line in Coconut source)
    except _Problem as e:  #125 (line in Coconut source)
        return _coconut_tail_call_of(Left)(e.args[0])  #126 (line in Coconut source)
    return _coconut_tail_call_of(Right)((tree, [t for t in found if (isinstance)(t, CommentToken)]))  #127 (line in Coconut source)


# What's between two things:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWith)  #112 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def spans(*xs: T.Any) -> SrcSpan:  #133 (line in Coconut source)
    """From the start of the first thing that's anywhere to the end of the last."""  #134 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(spanning, xs, SpanEmpty())  #135 (line in Coconut source)


# Making trees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spans)  #133 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    E = _coconut.TypeAliasType("E", 'Expr[SrcSpan]')  # type: _coconut.typing.TypeAlias  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    E = _coconut_type_alias('E', 'Expr[SrcSpan]', _coconut.globals())  #141 (line in Coconut source)



@_coconut_tco  #144 (line in Coconut source)
def makeConditionalExpr(e: E, rest: Maybe[(_coconut.typing.Tuple[E, E])]) -> E:  #144 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(e, (lambda r: CondExpr(e, r[0], r[1], spanning(e, r))), rest)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeConditionalExpr)  #144 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def makeBinOp(e: E, rest: _coconut.typing.Sequence[(_coconut.typing.Tuple[Op[SrcSpan], E])]) -> E:  #148 (line in Coconut source)
    """a - b - c from its first part, and each operator with what's after it."""  #149 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(_bin_op, rest, e)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeBinOp)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _bin_op(x: E, item: (_coconut.typing.Tuple[Op[SrcSpan], E])) -> E:  #153 (line in Coconut source)
    return _coconut_tail_call_of(BinaryOp)(  #153 (line in Coconut source)
        item[0], x, item[1], spanning(x, item[1]))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bin_op)  #153 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def addTrailer(e: E, trailers: _coconut.typing.Sequence[(_coconut.typing.Callable[[E], E])]) -> E:  #158 (line in Coconut source)
    """An expression with calls, subscripts, and attributes after it, each of them a function."""  #159 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(lambda x, f: f(x), trailers, e)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addTrailer)  #158 (line in Coconut source)


def trailerCall(args: (_coconut.typing.Tuple[_coconut.typing.Sequence[Argument[SrcSpan]], SrcSpan])) -> _coconut.typing.Callable[[E], E]:  #163 (line in Coconut source)
    return lambda e: Call(e, args[0], spanning(e, args[1]))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailerCall)  #163 (line in Coconut source)


def trailerDot(_dot: Token, name: Ident[SrcSpan]) -> _coconut.typing.Callable[[E], E]:  #167 (line in Coconut source)
    return lambda e: Dot(  #167 (line in Coconut source)
        e, name, spanning(e, name))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailerDot)  #167 (line in Coconut source)


def trailerSubscript(  #172 (line in Coconut source)
    opening: Token,  #173 (line in Coconut source)
    subscripts: (_coconut.typing.Tuple[_coconut.typing.Sequence[Slice[SrcSpan]], _coconut.typing.Optional[Token]]),  #174 (line in Coconut source)
    closing: Token) -> _coconut.typing.Callable[[E], E]:  #175 (line in Coconut source)
    """Slices, or an index, which is a tuple if there are many, or a comma after one."""  #177 (line in Coconut source)
    return lambda e: _subscript(e, *subscripts, spanning(e, closing))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailerSubscript)  #172 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def _subscript(e: E, subs: _coconut.typing.Sequence[Slice[SrcSpan]], comma: _coconut.typing.Optional[Token], span: SrcSpan) -> E:  #181 (line in Coconut source)

        if all(((isinstance)(s, SliceExpr) for s in subs)):  #188 (line in Coconut source)
            return Subscript(  #189 (line in Coconut source)
                e, makeTupleOrExpr([T.cast(T.Any, s).slice_expr for s in subs], comma), span)  #190 (line in Coconut source)
        return SlicedExpr(e, subs, span)  #192 (line in Coconut source)


else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('0 e, subs, comma, span', {"e": 'E', "subs": '_coconut.typing.Sequence[Slice[SrcSpan]]', "comma": '_coconut.typing.Optional[Token]', "span": 'SrcSpan', "return": 'E'})  #181 (line in Coconut source)
    def _subscript(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("subs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("comma" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("span" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #183 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("subs")  #183 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("comma")  #183 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("span")  #183 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_2  #183 (line in Coconut source)
                _coconut_match_set_name_subs = _coconut_match_temp_3  #183 (line in Coconut source)
                _coconut_match_set_name_comma = _coconut_match_temp_4  #183 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_5  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                e = _coconut_match_set_name_e  #183 (line in Coconut source)
                subs = _coconut_match_set_name_subs  #183 (line in Coconut source)
                comma = _coconut_match_set_name_comma  #183 (line in Coconut source)
                span = _coconut_match_set_name_span  #183 (line in Coconut source)
                if all(((isinstance)(s, SliceExpr) for s in subs)):  #188 (line in Coconut source)

                    return _coconut_tail_call_of(Subscript)(  #189 (line in Coconut source)
                        e, makeTupleOrExpr([T.cast(T.Any, s).slice_expr for s in subs], comma), span)  #190 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_1 = False  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("e" not in _coconut_match_kwargs) and ("subs" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("span" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_set_name_subs = _coconut_match_args[1]  #192 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("span")  #192 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_6  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_1 = True  #192 (line in Coconut source)
            if _coconut_match_check_1:  #192 (line in Coconut source)
                e = _coconut_match_set_name_e  #192 (line in Coconut source)
                subs = _coconut_match_set_name_subs  #192 (line in Coconut source)
                span = _coconut_match_set_name_span  #192 (line in Coconut source)

                return _coconut_tail_call_of(SlicedExpr)(e, subs, span)  #192 (line in Coconut source)



        if _coconut_match_check_1 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _subscript', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def makeTupleOrExpr(es: _coconut.typing.Sequence[E], comma: _coconut.typing.Optional[Token]) -> E:  #195 (line in Coconut source)
        """One expression, or a tuple of them if there are many, or a comma after them."""  #195 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((es,)))  #198 (line in Coconut source)
        _coconut_case_item_1 = es  #198 (line in Coconut source)
        if comma is None and _coconut.bool():  #198 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #198 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #198 (line in Coconut source)
            e = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)
            return e  #198 (line in Coconut source)
        if comma is None:  #199 (line in Coconut source)
            return Tuple(es, getSpan(es))  #199 (line in Coconut source)
        return Tuple(es, spanning(es, comma))  #200 (line in Coconut source)


else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('0 es, comma', {"es": '_coconut.typing.Sequence[E]', "comma": '_coconut.typing.Optional[Token]', "return": 'E'})  #195 (line in Coconut source)
    def makeTupleOrExpr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """One expression, or a tuple of them if there are many, or a comma after them."""  #195 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        if not _coconut_match_check_2:  #198 (line in Coconut source)
            if _coconut_match_args_len == 2:  #198 (line in Coconut source)
                if _coconut_match_args[1] is None:  #198 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #198 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 1):  #198 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_7[0]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)
                e = _coconut_match_set_name_e  #198 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #198 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([e], None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

                return e  #198 (line in Coconut source)

        if not _coconut_match_check_2:  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("es" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                if _coconut_match_args[1] is None:  #199 (line in Coconut source)
                    _coconut_match_set_name_es = _coconut_match_args[0]  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                es = _coconut_match_set_name_es  #199 (line in Coconut source)

                return _coconut_tail_call_of(Tuple)(es, getSpan(es))  #199 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("es" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("comma" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("es")  #200 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("comma")  #200 (line in Coconut source)
                _coconut_match_set_name_es = _coconut_match_temp_8  #200 (line in Coconut source)
                _coconut_match_set_name_comma = _coconut_match_temp_9  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)
                es = _coconut_match_set_name_es  #200 (line in Coconut source)
                comma = _coconut_match_set_name_comma  #200 (line in Coconut source)

                return _coconut_tail_call_of(Tuple)(es, spanning(es, comma))  #200 (line in Coconut source)



        if _coconut_match_check_2 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeTupleOrExpr', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




if TYPE_CHECKING:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def makeNormalAssignment(e: E, es: _coconut.typing.Sequence[E]) -> Statement[SrcSpan]:  #203 (line in Coconut source)
        """x = y = z, or only an expression."""  #203 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((es,)))  #206 (line in Coconut source)
        if _coconut.isinstance(es, _coconut.abc.Sequence) and not _coconut.isinstance(es, (_coconut.str, _coconut.bytes)) and _coconut.len(es) == 0:  #206 (line in Coconut source)
            return StmtExpr(e, getSpan(e))  #206 (line in Coconut source)
        return Assign([e, *es[:-1]], es[-1], spanning(e, es))  #207 (line in Coconut source)


else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('0 e, es', {"e": 'E', "es": '_coconut.typing.Sequence[E]', "return": 'Statement[SrcSpan]'})  #203 (line in Coconut source)
    def makeNormalAssignment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        """x = y = z, or only an expression."""  #203 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        if not _coconut_match_check_3:  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #206 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #206 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_3 = True  #206 (line in Coconut source)
            if _coconut_match_check_3:  #206 (line in Coconut source)
                e = _coconut_match_set_name_e  #206 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #206 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(e, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)

                return _coconut_tail_call_of(StmtExpr)(e, getSpan(e))  #206 (line in Coconut source)

        if not _coconut_match_check_3:  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("es" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #207 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("es")  #207 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_11  #207 (line in Coconut source)
                _coconut_match_set_name_es = _coconut_match_temp_12  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_3 = True  #207 (line in Coconut source)
            if _coconut_match_check_3:  #207 (line in Coconut source)
                e = _coconut_match_set_name_e  #207 (line in Coconut source)
                es = _coconut_match_set_name_es  #207 (line in Coconut source)

                return _coconut_tail_call_of(Assign)([e, *es[:-1]], es[-1], spanning(e, es))  #207 (line in Coconut source)



        if _coconut_match_check_3 is False:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeNormalAssignment', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)




@_coconut_tco  #210 (line in Coconut source)
def makeAugAssignment(e1: E, item: (_coconut.typing.Tuple[AssignOp[SrcSpan], E])) -> Statement[SrcSpan]:  #210 (line in Coconut source)
    return _coconut_tail_call_of(AugmentedAssign)(e1, item[0], item[1], spanning(e1, item[1]))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAugAssignment)  #210 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def makeAnnAssignment(target: E, item: (_coconut.typing.Tuple[E, Maybe[E]])) -> Statement[SrcSpan]:  #214 (line in Coconut source)
    return _coconut_tail_call_of(AnnotatedAssign)(item[0], target, item[1], spans(target, item[0], item[1]))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAnnAssignment)  #214 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def makeParam(  #218 (line in Coconut source)
    name: (_coconut.typing.Tuple[Ident[SrcSpan], Maybe[E]]),  #219 (line in Coconut source)
    default: Maybe[E]  #220 (line in Coconut source)
    ) -> Parameter[SrcSpan]:  #221 (line in Coconut source)
    return _coconut_tail_call_of(Param)(name[0], name[1], default, spans(name[0], name[1], default))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeParam)  #218 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def makeStarParam(star: Token, name: Maybe[(_coconut.typing.Tuple[Ident[SrcSpan], Maybe[E]])]) -> Parameter[SrcSpan]:  #225 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #225 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            elif _coconut.isinstance(name, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #225 (line in Coconut source)
                _coconut.match_unhandled(name)  #225 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #225 (line in Coconut source)
                    pass  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(name)  #225 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #227 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_1):  #227 (line in Coconut source)
            return EndPositional(getSpan(star))  #227 (line in Coconut source)
        if _coconut.isinstance(name, Just) and _coconut.bool():  #228 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #228 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #228 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #228 (line in Coconut source)
            _coconut_case_name_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            annotation = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            return VarArgsPos(  #228 (line in Coconut source)
                _coconut_case_name_0, annotation, spans(star, _coconut_case_name_0, annotation))  #229 (line in Coconut source)


        raise _coconut.NotImplementedError  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('2 star, name', {"star": 'Token', "name": 'Maybe[(_coconut.typing.Tuple[Ident[SrcSpan], Maybe[E]])]', "return": 'Parameter[SrcSpan]'})  #225 (line in Coconut source)
    def makeStarParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_4:  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("star" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_star = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #227 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_4 = True  #227 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #227 (line in Coconut source)
                        _coconut_match_check_4 = None  #227 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Nothing, 'Nothing', 0, ())  #227 (line in Coconut source)
            if _coconut_match_check_4:  #227 (line in Coconut source)
                star = _coconut_match_set_name_star  #227 (line in Coconut source)

                return _coconut_tail_call_of(EndPositional)(getSpan(star))  #227 (line in Coconut source)

        if not _coconut_match_check_4:  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("star" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                _coconut_match_set_name_star = _coconut_match_args[0]  #228 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #228 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #228 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #228 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #228 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_17[0]  #228 (line in Coconut source)
                            _coconut_match_set_name_annotation = _coconut_match_temp_17[1]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_4 = True  #228 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #228 (line in Coconut source)
                        _coconut_match_check_4 = None  #228 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Just, 'Just', 1, ())  #228 (line in Coconut source)
            if _coconut_match_check_4:  #228 (line in Coconut source)
                star = _coconut_match_set_name_star  #228 (line in Coconut source)
                name = _coconut_match_set_name_name  #228 (line in Coconut source)
                annotation = _coconut_match_set_name_annotation  #228 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #228 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(star, Just((name, annotation)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)

                return _coconut_tail_call_of(VarArgsPos)(  #228 (line in Coconut source)
                    name, annotation, spans(star, name, annotation))  #229 (line in Coconut source)



        if not _coconut_match_check_4:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeStarParam', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #225 (line in Coconut source)




@_coconut_tco  #233 (line in Coconut source)
def makeStarStarParam(  #233 (line in Coconut source)
    stars: Token,  #234 (line in Coconut source)
    item: (_coconut.typing.Tuple[Ident[SrcSpan], Maybe[E]])  #235 (line in Coconut source)
    ) -> Parameter[SrcSpan]:  #236 (line in Coconut source)
    return _coconut_tail_call_of(VarArgsKeyword)(item[0], item[1], spans(stars, *item))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeStarStarParam)  #233 (line in Coconut source)


if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def makeTupleParam(names: AnyParamTuple[SrcSpan], default: Maybe[E]) -> Parameter[SrcSpan]:  #240 (line in Coconut source)
        """Python 2's parameters, which can be tuples of names."""  #240 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, ParamTupleName, 'ParamTupleName', 2)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        if _coconut.isinstance(names, ParamTupleName):  #243 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(ParamTupleName)(names))[0]  #243 (line in Coconut source)
            return Param(  #243 (line in Coconut source)
                name, nothing, default, spanning(name, default))  #244 (line in Coconut source)
        return UnPackTuple(names, default, spanning(names, default))  #246 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('0 names, default', {"names": 'AnyParamTuple[SrcSpan]', "default": 'Maybe[E]', "return": 'Parameter[SrcSpan]'})  #240 (line in Coconut source)
    def makeTupleParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
        """Python 2's parameters, which can be tuples of names."""  #240 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_5:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ParamTupleName if TYPE_CHECKING or _coconut_type(ParamTupleName) is _coconut_type else _coconut_checkable(ParamTupleName)):  #243 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, ParamTupleName, 'ParamTupleName', 2)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_19  #243 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[0]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_5 = True  #243 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #243 (line in Coconut source)
                        _coconut_match_check_5 = None  #243 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, ParamTupleName, 'ParamTupleName', 2, ())  #243 (line in Coconut source)
            if _coconut_match_check_5:  #243 (line in Coconut source)
                name = _coconut_match_set_name_name  #243 (line in Coconut source)
                default = _coconut_match_set_name_default  #243 (line in Coconut source)

                return _coconut_tail_call_of(Param)(  #243 (line in Coconut source)
                    name, nothing, default, spanning(name, default))  #244 (line in Coconut source)

        if not _coconut_match_check_5:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #246 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #246 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_21  #246 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_22  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_5 = True  #246 (line in Coconut source)
            if _coconut_match_check_5:  #246 (line in Coconut source)
                names = _coconut_match_set_name_names  #246 (line in Coconut source)
                default = _coconut_match_set_name_default  #246 (line in Coconut source)

                return _coconut_tail_call_of(UnPackTuple)(names, default, spanning(names, default))  #246 (line in Coconut source)



        if not _coconut_match_check_5:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeTupleParam', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_1)  #240 (line in Coconut source)




@_coconut_tco  #249 (line in Coconut source)
def makeComprehension(e: E, clause: CompFor[SrcSpan]) -> Comprehension[SrcSpan]:  #249 (line in Coconut source)
    return _coconut_tail_call_of(Comprehension)(ComprehensionExpr(e), clause, spanning(e, clause))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeComprehension)  #249 (line in Coconut source)


if TYPE_CHECKING:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def makeParenOrGenerator(opening: Token, x: _coconut.typing.Union[E, Comprehension[SrcSpan]], closing: Token) -> E:  #253 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(Comprehension, _coconut.typing.cast(Comprehension, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #255 (line in Coconut source)
            _coconut_case_x_0 = x  #255 (line in Coconut source)
            return Generator(  #255 (line in Coconut source)
                _coconut_case_x_0, spanning(opening, closing))  #256 (line in Coconut source)
        return Paren(T.cast(E, x), spanning(opening, closing))  #258 (line in Coconut source)


else:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    @_coconut_match_params('0 opening, x, closing', {"opening": 'Token', "x": '_coconut.typing.Union[E, Comprehension[SrcSpan]]', "closing": 'Token', "return": 'E'})  #253 (line in Coconut source)
    def makeParenOrGenerator(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #253 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #253 (line in Coconut source)
        if not _coconut_match_check_6:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opening" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("closing" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opening")  #255 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #255 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("closing")  #255 (line in Coconut source)
                _coconut_match_set_name_opening = _coconut_match_temp_23  #255 (line in Coconut source)
                _coconut_match_set_name_closing = _coconut_match_temp_25  #255 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Comprehension):  #255 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_6 = True  #255 (line in Coconut source)
            if _coconut_match_check_6:  #255 (line in Coconut source)
                opening = _coconut_match_set_name_opening  #255 (line in Coconut source)
                x = _coconut_match_set_name_x  #255 (line in Coconut source)
                closing = _coconut_match_set_name_closing  #255 (line in Coconut source)

                return _coconut_tail_call_of(Generator)(  #255 (line in Coconut source)
                    x, spanning(opening, closing))  #256 (line in Coconut source)

        if not _coconut_match_check_6:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opening" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("closing" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opening")  #258 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #258 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("closing")  #258 (line in Coconut source)
                _coconut_match_set_name_opening = _coconut_match_temp_26  #258 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #258 (line in Coconut source)
                _coconut_match_set_name_closing = _coconut_match_temp_28  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_6 = True  #258 (line in Coconut source)
            if _coconut_match_check_6:  #258 (line in Coconut source)
                opening = _coconut_match_set_name_opening  #258 (line in Coconut source)
                x = _coconut_match_set_name_x  #258 (line in Coconut source)
                closing = _coconut_match_set_name_closing  #258 (line in Coconut source)

                return _coconut_tail_call_of(Paren)(T.cast(E, x), spanning(opening, closing))  #258 (line in Coconut source)



        if _coconut_match_check_6 is False:  #253 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeParenOrGenerator', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)




if TYPE_CHECKING:  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def makeListForm(opening: Token, x: _coconut.typing.Union[E, Comprehension[SrcSpan]], closing: Token) -> E:  #261 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Tuple, 'Tuple', 2)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Comprehension, _coconut.typing.cast(Comprehension, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #263 (line in Coconut source)
            _coconut_case_x_1 = x  #263 (line in Coconut source)
            return ListComp(  #263 (line in Coconut source)
                _coconut_case_x_1, spanning(opening, closing))  #264 (line in Coconut source)
        if _coconut.isinstance(x, Tuple):  #266 (line in Coconut source)
            es = _coconut.data_fields_tuple(_coconut.fields_of(Tuple)(x))[0]  #266 (line in Coconut source)
            return List(es, spanning(opening, closing))  #266 (line in Coconut source)
        return List([T.cast(E, x),], spanning(opening, closing))  #267 (line in Coconut source)


else:  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    @_coconut_match_params('0 opening, x, closing', {"opening": 'Token', "x": '_coconut.typing.Union[E, Comprehension[SrcSpan]]', "closing": 'Token', "return": 'E'})  #261 (line in Coconut source)
    def makeListForm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #261 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #261 (line in Coconut source)
        if not _coconut_match_check_7:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opening" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("closing" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opening")  #263 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #263 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("closing")  #263 (line in Coconut source)
                _coconut_match_set_name_opening = _coconut_match_temp_29  #263 (line in Coconut source)
                _coconut_match_set_name_closing = _coconut_match_temp_31  #263 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, Comprehension):  #263 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_7 = True  #263 (line in Coconut source)
            if _coconut_match_check_7:  #263 (line in Coconut source)
                opening = _coconut_match_set_name_opening  #263 (line in Coconut source)
                x = _coconut_match_set_name_x  #263 (line in Coconut source)
                closing = _coconut_match_set_name_closing  #263 (line in Coconut source)

                return _coconut_tail_call_of(ListComp)(  #263 (line in Coconut source)
                    x, spanning(opening, closing))  #264 (line in Coconut source)

        if not _coconut_match_check_7:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opening" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("closing" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_set_name_opening = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #266 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("closing")  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Tuple if TYPE_CHECKING or _coconut_type(Tuple) is _coconut_type else _coconut_checkable(Tuple)):  #266 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, Tuple, 'Tuple', 2)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    _coconut_match_set_name_closing = _coconut_match_temp_33  #266 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_es = _coconut_match_temp_34[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_7 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #266 (line in Coconut source)
                        _coconut_match_check_7 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_32, Tuple, 'Tuple', 2, ())  #266 (line in Coconut source)
            if _coconut_match_check_7:  #266 (line in Coconut source)
                opening = _coconut_match_set_name_opening  #266 (line in Coconut source)
                es = _coconut_match_set_name_es  #266 (line in Coconut source)
                closing = _coconut_match_set_name_closing  #266 (line in Coconut source)

                return _coconut_tail_call_of(List)(es, spanning(opening, closing))  #266 (line in Coconut source)

        if not _coconut_match_check_7:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #267 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("opening" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("closing" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opening")  #267 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #267 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("closing")  #267 (line in Coconut source)
                _coconut_match_set_name_opening = _coconut_match_temp_35  #267 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #267 (line in Coconut source)
                _coconut_match_set_name_closing = _coconut_match_temp_37  #267 (line in Coconut source)
                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                    _coconut_match_check_7 = True  #267 (line in Coconut source)
            if _coconut_match_check_7:  #267 (line in Coconut source)
                opening = _coconut_match_set_name_opening  #267 (line in Coconut source)
                x = _coconut_match_set_name_x  #267 (line in Coconut source)
                closing = _coconut_match_set_name_closing  #267 (line in Coconut source)

                return _coconut_tail_call_of(List)([T.cast(E, x),], spanning(opening, closing))  #267 (line in Coconut source)



        if not _coconut_match_check_7:  #261 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeListForm', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_2)  #261 (line in Coconut source)




if TYPE_CHECKING:  #270 (line in Coconut source)
    _Entry = _coconut.TypeAliasType("_Entry", 'DictKeyDatumList[SrcSpan]')  # type: _coconut.typing.TypeAlias  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    _Entry = _coconut_type_alias('_Entry', 'DictKeyDatumList[SrcSpan]', _coconut.globals())  #270 (line in Coconut source)



if TYPE_CHECKING:  #273 (line in Coconut source)
    def makeDictionary(first: _Entry, rest: _coconut.typing.Union[CompFor[SrcSpan], _coconut.typing.Sequence[_Entry]]) -> _coconut.typing.Callable[[SrcSpan], T.Any]:  #273 (line in Coconut source)
        """A dict from its first part, and a clause of a comprehension or its other parts."""  #273 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(CompFor, _coconut.typing.cast(CompFor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #276 (line in Coconut source)
        if _coconut.is_instance(rest, _coconut_case_instance_4):  #276 (line in Coconut source)
            _coconut_case_rest_0 = rest  #276 (line in Coconut source)
            return _coconut_partial(DictComp,  #276 (line in Coconut source)
                Comprehension(ComprehensionDict(first), _coconut_case_rest_0, spanning(first, _coconut_case_rest_0)))  #277 (line in Coconut source)
        return _coconut_partial(Dictionary, [first, *T.cast(T.Any, rest)])  #279 (line in Coconut source)


else:  #273 (line in Coconut source)
    @_coconut_match_params('0 first, rest', {"first": '_Entry', "rest": '_coconut.typing.Union[CompFor[SrcSpan], _coconut.typing.Sequence[_Entry]]', "return": '_coconut.typing.Callable[[SrcSpan], T.Any]'})  #273 (line in Coconut source)
    def makeDictionary(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """A dict from its first part, and a clause of a comprehension or its other parts."""  #273 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_8:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("first")  #276 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #276 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_38  #276 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_39, CompFor):  #276 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_39  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_8 = True  #276 (line in Coconut source)
            if _coconut_match_check_8:  #276 (line in Coconut source)
                first = _coconut_match_set_name_first  #276 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #276 (line in Coconut source)

                return _coconut_partial(DictComp,  #276 (line in Coconut source)
                    Comprehension(ComprehensionDict(first), rest, spanning(first, rest)))  #277 (line in Coconut source)

        if not _coconut_match_check_8:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("first")  #279 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #279 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_40  #279 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_41  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_8 = True  #279 (line in Coconut source)
            if _coconut_match_check_8:  #279 (line in Coconut source)
                first = _coconut_match_set_name_first  #279 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #279 (line in Coconut source)

                return _coconut_partial(Dictionary, [first, *T.cast(T.Any, rest)])  #279 (line in Coconut source)



        if _coconut_match_check_8 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeDictionary', _coconut_match_args, _coconut_match_kwargs)  #273 (line in Coconut source)




if TYPE_CHECKING:  #282 (line in Coconut source)
    def makeSet(e: E, rest: _coconut.typing.Union[CompFor[SrcSpan], _coconut.typing.Sequence[E]]) -> _coconut.typing.Callable[[SrcSpan], T.Any]:  #282 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(CompFor, _coconut.typing.cast(CompFor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #284 (line in Coconut source)
        if _coconut.is_instance(rest, _coconut_case_instance_5):  #284 (line in Coconut source)
            _coconut_case_rest_1 = rest  #284 (line in Coconut source)
            return _coconut_partial(SetComp, makeComprehension(e, _coconut_case_rest_1))  #284 (line in Coconut source)
        return _coconut_partial(Set, [e, *T.cast(T.Any, rest)])  #285 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_match_params('0 e, rest', {"e": 'E', "rest": '_coconut.typing.Union[CompFor[SrcSpan], _coconut.typing.Sequence[E]]', "return": '_coconut.typing.Callable[[SrcSpan], T.Any]'})  #282 (line in Coconut source)
    def makeSet(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_9:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #284 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #284 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_42  #284 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, CompFor):  #284 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_43  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_9 = True  #284 (line in Coconut source)
            if _coconut_match_check_9:  #284 (line in Coconut source)
                e = _coconut_match_set_name_e  #284 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #284 (line in Coconut source)

                return _coconut_partial(SetComp, makeComprehension(e, rest))  #284 (line in Coconut source)

        if not _coconut_match_check_9:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #285 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #285 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_44  #285 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_45  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_9 = True  #285 (line in Coconut source)
            if _coconut_match_check_9:  #285 (line in Coconut source)
                e = _coconut_match_set_name_e  #285 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #285 (line in Coconut source)

                return _coconut_partial(Set, [e, *T.cast(T.Any, rest)])  #285 (line in Coconut source)



        if _coconut_match_check_9 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeSet', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




@_coconut_tco  #288 (line in Coconut source)
def makeRelative(  #288 (line in Coconut source)
    dots: _coconut.typing.Sequence[Token],  #289 (line in Coconut source)
    name: Maybe[DottedName[SrcSpan]]  #290 (line in Coconut source)
    ) -> ImportRelative[SrcSpan]:  #291 (line in Coconut source)
    """A module to import from, where ... is a token of its own."""  #292 (line in Coconut source)
    return _coconut_tail_call_of(ImportRelative)(  #293 (line in Coconut source)
        sum((3 if (isinstance)(t, EllipsisToken) else 1 for t in dots)),  #294 (line in Coconut source)
        name,  #295 (line in Coconut source)
        spanning(dots, name))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelative)  #288 (line in Coconut source)


def makeCall(  #300 (line in Coconut source)
    opening: Token,  #301 (line in Coconut source)
    args: _coconut.typing.Sequence[Argument[SrcSpan]],  #302 (line in Coconut source)
    closing: Token) -> (  #303 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[Argument[SrcSpan]], SrcSpan]):  #304 (line in Coconut source)
    return (args, spanning(opening, closing))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeCall)  #300 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def checkArguments(args: _coconut.typing.Sequence[Argument[SrcSpan]], modern: bool) -> _coconut.typing.Sequence[Argument[SrcSpan]]:  #308 (line in Coconut source)
        """
    checkArguments :: [ArgumentSpan] -> P [ArgumentSpan]
    -- are a call's arguments in an order that they can be in?
    """  #308 (line in Coconut source)

        return _checked_arguments(args, modern, args, 1)  #314 (line in Coconut source)


else:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    @_coconut_match_params('0 args, modern', {"args": '_coconut.typing.Sequence[Argument[SrcSpan]]', "modern": 'bool', "return": '_coconut.typing.Sequence[Argument[SrcSpan]]'})  #308 (line in Coconut source)
    def checkArguments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
        """
    checkArguments :: [ArgumentSpan] -> P [ArgumentSpan]
    -- are a call's arguments in an order that they can be in?
    """  #308 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        if not _coconut_match_check_10:  #314 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("modern" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #314 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("modern")  #314 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_46  #314 (line in Coconut source)
                _coconut_match_set_name_modern = _coconut_match_temp_47  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_10 = True  #314 (line in Coconut source)
            if _coconut_match_check_10:  #314 (line in Coconut source)
                args = _coconut_match_set_name_args  #314 (line in Coconut source)
                modern = _coconut_match_set_name_modern  #314 (line in Coconut source)

                return _coconut_tail_call_of(_checked_arguments)(args, modern, args, 1)  #314 (line in Coconut source)



        if _coconut_match_check_10 is False:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def checkArguments', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)




if TYPE_CHECKING:  #317 (line in Coconut source)
    @_coconut_tco  #317 (line in Coconut source)
    def _checked_arguments(args: _coconut.typing.Sequence[Argument[SrcSpan]], modern: bool, rest: _coconut.typing.Sequence[Argument[SrcSpan]], state: int) -> _coconut.typing.Sequence[Argument[SrcSpan]]:  #317 (line in Coconut source)
        """
    The state is what was there before: 1 is nothing but positional arguments, 2
    is arguments with names, 3 is a * argument, 4 is both of those, and 5 is a **
    argument. Since Python 3.5, more of them can come after a * or ** argument.
    """  #317 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, ArgKeyword, 'ArgKeyword', 3)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ArgVarArgsKeyword, 'ArgVarArgsKeyword', 2)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ArgVarArgsPos, 'ArgVarArgsPos', 2)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #329 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) == 0:  #329 (line in Coconut source)
            return args  #329 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #330 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 1 and _coconut.bool():  #330 (line in Coconut source)
            _coconut_case_item_3 = rest[0]  # pyright: ignore[reportGeneralTypeIssues]  #330 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, ArgKeyword)  #330 (line in Coconut source)
            _coconut_case_arg_0 = _coconut_case_item_3  #331 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(rest)[1:]  #331 (line in Coconut source)
            return (_after_double_star(_coconut_case_arg_0) if state == 5 and not modern  #331 (line in Coconut source)
                else _checked_arguments(  #332 (line in Coconut source)
                    args, modern, _coconut_case_rest_2, 2 if state == 1 else 4 if state == 3 else state))  #333 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #336 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 1 and _coconut.bool():  #336 (line in Coconut source)
            _coconut_case_arg_1 = _coconut_sentinel  #336 (line in Coconut source)
            _coconut_case_item_4 = rest[0]  # pyright: ignore[reportGeneralTypeIssues]  #336 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, ArgVarArgsKeyword)  #336 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.list(rest)[1:]  #337 (line in Coconut source)
            return (_after_double_star(_coconut_case_arg_1) if state == 5 and not modern  #337 (line in Coconut source)
                else _checked_arguments(args, modern, _coconut_case_rest_3, 5))  #338 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #340 (line in Coconut source)
        _coconut_case_item_5 = rest  #340 (line in Coconut source)
        if state == 5 and _coconut.bool():  #340 (line in Coconut source)
            _coconut_case_arg_2 = _coconut_sentinel  #340 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #340 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) >= 1  #340 (line in Coconut source)
            return _after_double_star(_coconut_case_arg_2)  #340 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #341 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 1 and _coconut.bool():  #341 (line in Coconut source)
            _coconut_case_arg_3 = _coconut_sentinel  #341 (line in Coconut source)
            _coconut_case_item_6 = rest[0]  # pyright: ignore[reportGeneralTypeIssues]  #341 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, ArgVarArgsPos)  #341 (line in Coconut source)
            _coconut_case_rest_4 = _coconut.list(rest)[1:]  #342 (line in Coconut source)
            return (spanError(_coconut_case_arg_3, "there must not be two *arguments in an argument list")  #342 (line in Coconut source)
                if state in (3, 4) and not modern  #343 (line in Coconut source)
                else _checked_arguments(  #344 (line in Coconut source)
                    args, modern, _coconut_case_rest_4, 3 if state == 1 else state if modern else 3))  #345 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #348 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 1:  #349 (line in Coconut source)
            _coconut_case_arg_4 = _coconut_sentinel  #348 (line in Coconut source)
            _coconut_case_rest_5 = _coconut.list(rest)[1:]  #349 (line in Coconut source)
            return (_checked_arguments(args, modern, _coconut_case_rest_5, state) if state == 1 or state == 3 and modern  #349 (line in Coconut source)
                else spanError(  #350 (line in Coconut source)
                    _coconut_case_arg_4,  #351 (line in Coconut source)
                    "a positional argument must not follow a "  #352 (line in Coconut source)
                    + ("keyword argument" if state == 2 or modern else "*argument")))  #353 (line in Coconut source)


        raise _coconut.NotImplementedError  #317 (line in Coconut source)
else:  #317 (line in Coconut source)
    @_coconut_tco  #317 (line in Coconut source)
    @_coconut_match_params('3 args, modern, rest, state', {"args": '_coconut.typing.Sequence[Argument[SrcSpan]]', "modern": 'bool', "rest": '_coconut.typing.Sequence[Argument[SrcSpan]]', "state": 'int', "return": '_coconut.typing.Sequence[Argument[SrcSpan]]'})  #317 (line in Coconut source)
    def _checked_arguments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)
        """
    The state is what was there before: 1 is nothing but positional arguments, 2
    is arguments with names, 3 is a * argument, 4 is both of those, and 5 is a **
    argument. Since Python 3.5, more of them can come after a * or ** argument.
    """  #317 (line in Coconut source)
        while True:  #317 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #317 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #317 (line in Coconut source)
            if not _coconut_match_check_11:  #329 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #329 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[0]  #329 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2]  #329 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 0):  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_11 = True  #329 (line in Coconut source)
                if _coconut_match_check_11:  #329 (line in Coconut source)
                    args = _coconut_match_set_name_args  #329 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #329 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(args, _, [], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)

                    return args  #329 (line in Coconut source)

            if not _coconut_match_check_11:  #330 (line in Coconut source)
                if not TYPE_CHECKING:  #330 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if 3 <= _coconut_match_args_len <= 4 else -1  #330 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #330 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ("modern" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[0]  #330 (line in Coconut source)
                        _coconut_match_set_name_modern = _coconut_match_args[1]  #330 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[2]  #330 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #330 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) >= 1):  #330 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_49[0]  #330 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_49[0]  #330 (line in Coconut source)
                            _coconut_match_set_name_state = _coconut_match_temp_50  #330 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_51, ArgKeyword if TYPE_CHECKING or _coconut_type(ArgKeyword) is _coconut_type else _coconut_checkable(ArgKeyword)):  #330 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, ArgKeyword, 'ArgKeyword', 3)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut.list(_coconut_match_temp_49)[1:]  #330 (line in Coconut source)
                                if _coconut_match_temp_52 is not None:  #330 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_53  #330 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                        _coconut_match_check_11 = True  #330 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #330 (line in Coconut source)
                                    _coconut_match_check_11 = None  #330 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_51, ArgKeyword, 'ArgKeyword', 3, ())  #330 (line in Coconut source)
                    if _coconut_match_check_11:  #330 (line in Coconut source)
                        args = _coconut_match_set_name_args  #330 (line in Coconut source)
                        modern = _coconut_match_set_name_modern  #330 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #330 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #330 (line in Coconut source)
                        state = _coconut_match_set_name_state  #330 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #330 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(args, modern, [ArgKeyword(_, _, _) as arg] + rest, state)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #330 (line in Coconut source)

                        if state == 5 and not modern:  #331 (line in Coconut source)
                            return _coconut_tail_call_of(_after_double_star)(arg)  #331 (line in Coconut source)
                        try:  #332 (line in Coconut source)
                            _coconut_tre_check_0 = _checked_arguments is _coconut_recursive_func_0  #332 (line in Coconut source)
                        except _coconut.NameError:  #332 (line in Coconut source)
                            _coconut_tre_check_0 = False  #332 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #332 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #330 (line in Coconut source)
                                    args, modern, rest, 2 if state == 1 else 4 if state == 3 else state,), {}  #333 (line in Coconut source)
                            continue  #330 (line in Coconut source)
                        else:  #332 (line in Coconut source)
                            return _coconut_tail_call_of(_checked_arguments)(  #332 (line in Coconut source)
                                    args, modern, rest, 2 if state == 1 else 4 if state == 3 else state)  #333 (line in Coconut source)


            if not _coconut_match_check_11:  #336 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #336 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #336 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ("modern" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[0]  #336 (line in Coconut source)
                        _coconut_match_set_name_modern = _coconut_match_args[1]  #336 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[2]  #336 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #336 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_54, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_54) >= 1):  #336 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_54[0]  #336 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_temp_54[0]  #336 (line in Coconut source)
                            _coconut_match_set_name_state = _coconut_match_temp_55  #336 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_56, ArgVarArgsKeyword if TYPE_CHECKING or _coconut_type(ArgVarArgsKeyword) is _coconut_type else _coconut_checkable(ArgVarArgsKeyword)):  #336 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, ArgVarArgsKeyword, 'ArgVarArgsKeyword', 2)  # type: _coconut_matched_fields  #336 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut.list(_coconut_match_temp_54)[1:]  #336 (line in Coconut source)
                                if _coconut_match_temp_57 is not None:  #336 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_58  #336 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                        _coconut_match_check_11 = True  #336 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #336 (line in Coconut source)
                                    _coconut_match_check_11 = None  #336 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_56, ArgVarArgsKeyword, 'ArgVarArgsKeyword', 2, ())  #336 (line in Coconut source)
                    if _coconut_match_check_11:  #336 (line in Coconut source)
                        args = _coconut_match_set_name_args  #336 (line in Coconut source)
                        modern = _coconut_match_set_name_modern  #336 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #336 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #336 (line in Coconut source)
                        state = _coconut_match_set_name_state  #336 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #336 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(args, modern, [ArgVarArgsKeyword(_, _) as arg] + rest, state)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)

                        if state == 5 and not modern:  #337 (line in Coconut source)
                            return _coconut_tail_call_of(_after_double_star)(arg)  #337 (line in Coconut source)
                        try:  #338 (line in Coconut source)
                            _coconut_tre_check_0 = _checked_arguments is _coconut_recursive_func_0  #338 (line in Coconut source)
                        except _coconut.NameError:  #338 (line in Coconut source)
                            _coconut_tre_check_0 = False  #338 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #338 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (args, modern, rest, 5,), {}  #336 (line in Coconut source)
                            continue  #336 (line in Coconut source)
                        else:  #338 (line in Coconut source)
                            return _coconut_tail_call_of(_checked_arguments)(args, modern, rest, 5)  #338 (line in Coconut source)


            if not _coconut_match_check_11:  #340 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #340 (line in Coconut source)
                if _coconut_match_args_len == 4:  #340 (line in Coconut source)
                    if _coconut_match_args[3] == 5:  #340 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_args[2]  #340 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_59, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_59) >= 1):  #340 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_59[0]  #340 (line in Coconut source)
                            if not _coconut_match_kwargs:  #340 (line in Coconut source)
                                _coconut_match_check_11 = True  #340 (line in Coconut source)
                if _coconut_match_check_11:  #340 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #340 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #340 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, [arg] + _, 5)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #340 (line in Coconut source)

                    return _coconut_tail_call_of(_after_double_star)(arg)  #340 (line in Coconut source)

            if not _coconut_match_check_11:  #341 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #341 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <=  #341 (line in Coconut source)
                        _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ("modern" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[0]  #341 (line in Coconut source)
                        _coconut_match_set_name_modern = _coconut_match_args[1]  #341 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_args[2]  #341 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #341 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_60, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_60) >= 1):  #341 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_60[0]  #341 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_60[0]  #341 (line in Coconut source)
                            _coconut_match_set_name_state = _coconut_match_temp_61  #341 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, ArgVarArgsPos if TYPE_CHECKING or _coconut_type(ArgVarArgsPos) is _coconut_type else _coconut_checkable(ArgVarArgsPos)):  #341 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, ArgVarArgsPos, 'ArgVarArgsPos', 2)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                                _coconut_match_temp_64 = _coconut.list(_coconut_match_temp_60)[1:]  #341 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #341 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_64  #341 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                                        _coconut_match_check_11 = True  #341 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #341 (line in Coconut source)
                                    _coconut_match_check_11 = None  #341 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_62, ArgVarArgsPos, 'ArgVarArgsPos', 2, ())  #341 (line in Coconut source)
                    if _coconut_match_check_11:  #341 (line in Coconut source)
                        args = _coconut_match_set_name_args  #341 (line in Coconut source)
                        modern = _coconut_match_set_name_modern  #341 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #341 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #341 (line in Coconut source)
                        state = _coconut_match_set_name_state  #341 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types)):  #341 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(args, modern, [ArgVarArgsPos(_, _) as arg] + rest, state)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #341 (line in Coconut source)

                        if state in (3, 4) and not modern:  #343 (line in Coconut source)
                            return _coconut_tail_call_of(spanError)(arg, "there must not be two *arguments in an argument list")  #342 (line in Coconut source)
                        try:  #344 (line in Coconut source)
                            _coconut_tre_check_0 = _checked_arguments is _coconut_recursive_func_0  #344 (line in Coconut source)
                        except _coconut.NameError:  #344 (line in Coconut source)
                            _coconut_tre_check_0 = False  #344 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #344 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #341 (line in Coconut source)
                                    args, modern, rest, 3 if state == 1 else state if modern else 3,), {}  #345 (line in Coconut source)
                            continue  #341 (line in Coconut source)
                        else:  #344 (line in Coconut source)
                            return _coconut_tail_call_of(_checked_arguments)(  #344 (line in Coconut source)
                                    args, modern, rest, 3 if state == 1 else state if modern else 3)  #345 (line in Coconut source)


            if not _coconut_match_check_11:  #348 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #348 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ("modern" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[0]  #348 (line in Coconut source)
                        _coconut_match_set_name_modern = _coconut_match_args[1]  #348 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_args[2]  #348 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #348 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_65, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_65) >= 1):  #348 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_65[0]  #348 (line in Coconut source)
                            _coconut_match_set_name_state = _coconut_match_temp_66  #348 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut.list(_coconut_match_temp_65)[1:]  #348 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_67  #348 (line in Coconut source)
                            if not _coconut_match_kwargs:  #348 (line in Coconut source)
                                _coconut_match_check_11 = True  #348 (line in Coconut source)
                    if _coconut_match_check_11:  #348 (line in Coconut source)
                        args = _coconut_match_set_name_args  #348 (line in Coconut source)
                        modern = _coconut_match_set_name_modern  #348 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #348 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #348 (line in Coconut source)
                        state = _coconut_match_set_name_state  #348 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #348 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(args, modern, [arg] + rest, state)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #348 (line in Coconut source)

                        if state == 1 or state == 3 and modern:  #349 (line in Coconut source)
                            try:  #349 (line in Coconut source)
                                _coconut_tre_check_0 = _checked_arguments is _coconut_recursive_func_0  #349 (line in Coconut source)
                            except _coconut.NameError:  #349 (line in Coconut source)
                                _coconut_tre_check_0 = False  #349 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #349 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (args, modern, rest, state,), {}  #348 (line in Coconut source)
                                continue  #348 (line in Coconut source)
                            else:  #349 (line in Coconut source)
                                return _coconut_tail_call_of(_checked_arguments)(args, modern, rest, state)  #349 (line in Coconut source)
                        return _coconut_tail_call_of(spanError)(  #350 (line in Coconut source)
                                arg,  #351 (line in Coconut source)
                                "a positional argument must not follow a "  #352 (line in Coconut source)
                                + ("keyword argument" if state == 2 or modern else "*argument"))  #353 (line in Coconut source)



            if not _coconut_match_check_11:  #317 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _checked_arguments', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_3)  #317 (line in Coconut source)
            return None  #317 (line in Coconut source)

    _coconut_recursive_func_0 = _checked_arguments  #317 (line in Coconut source)



@_coconut_tco  #358 (line in Coconut source)
def _after_double_star(arg: Argument[SrcSpan]) -> T.Any:  #358 (line in Coconut source)
    return _coconut_tail_call_of(spanError)(arg, "an **argument must not be followed by any other arguments")  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_double_star)  #358 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def checkParameters(params: _coconut.typing.Sequence[Parameter[SrcSpan]]) -> _coconut.typing.Sequence[Parameter[SrcSpan]]:  #362 (line in Coconut source)
    """
    checkParameters :: [ParameterSpan] -> P [ParameterSpan]
    -- are a function's parameters in an order that they can be in?
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(_checked_parameters)(params, _after_slash(params), False)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkParameters)  #362 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _after_slash(params: _coconut.typing.Sequence[Parameter[SrcSpan]]) -> _coconut.typing.Sequence[Parameter[SrcSpan]]:  #370 (line in Coconut source)
    """The parameters after a /, which can only come after others that have no *."""  #371 (line in Coconut source)
    _coconut_where_slashes_0 = [i for i, p in enumerate(params) if (isinstance)(p, EndPositionalOnly)]  #377 (line in Coconut source)


    if not _coconut_where_slashes_0:  #373 (line in Coconut source)
        return params  #373 (line in Coconut source)
    if (len(_coconut_where_slashes_0) == 1  #373 (line in Coconut source)
        and _coconut_where_slashes_0[0] > 0  #374 (line in Coconut source)
        and all(((isinstance)(p, Param) for p in params[:_coconut_where_slashes_0[0]]))):  #375 (line in Coconut source)
        return params[_coconut_where_slashes_0[0] + 1:]  #373 (line in Coconut source)
    return _coconut_tail_call_of(spanError)(params[_coconut_where_slashes_0[-1]], "a / must not be first, or follow another / or a *parameter")  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_slash)  #370 (line in Coconut source)


if TYPE_CHECKING:  #380 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    def _checked_parameters(params: _coconut.typing.Sequence[Parameter[SrcSpan]], rest: _coconut.typing.Sequence[Parameter[SrcSpan]], star: bool) -> _coconut.typing.Sequence[Parameter[SrcSpan]]:  #380 (line in Coconut source)
        """Whether there was a * before is the last argument."""  #380 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, VarArgsKeyword, 'VarArgsKeyword', 3)  # type: _coconut_matched_fields  #387 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, VarArgsKeyword, 'VarArgsKeyword', 3)  # type: _coconut_matched_fields  #388 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, EndPositional, 'EndPositional', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, VarArgsPos, 'VarArgsPos', 3)  # type: _coconut_matched_fields  #391 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #387 (line in Coconut source)
        if (_coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) == 0 or _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) == 1) and _coconut.bool():  #387 (line in Coconut source)
            return params  #387 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #388 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 2 and _coconut.bool():  #388 (line in Coconut source)
            _coconut_case_item_7 = rest[0]  # pyright: ignore[reportGeneralTypeIssues]  #388 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, VarArgsKeyword)  #388 (line in Coconut source)
            _coconut_case_param_0 = rest[1]  # pyright: ignore[reportGeneralTypeIssues]  #388 (line in Coconut source)
            return spanError(  #388 (line in Coconut source)
                _coconut_case_param_0, "a **parameter must not be followed by any other parameters")  #389 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #391 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 1 and _coconut.bool():  #391 (line in Coconut source)
            _coconut_case_item_8 = rest[0]  # pyright: ignore[reportGeneralTypeIssues]  #391 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_8, EndPositional) or _coconut.isinstance(_coconut_case_item_8, VarArgsPos))  #391 (line in Coconut source)
            _coconut_case_param_1 = _coconut_case_item_8  #392 (line in Coconut source)
            _coconut_case_rest_6 = _coconut.list(rest)[1:]  #392 (line in Coconut source)
            return (spanError(_coconut_case_param_1, "there must not be two *parameters in a parameter list") if star  #392 (line in Coconut source)
                else _checked_parameters(params, _coconut_case_rest_6, True))  #393 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #395 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) >= 1:  #395 (line in Coconut source)
            _coconut_case_rest_7 = _coconut.list(rest)[1:]  #395 (line in Coconut source)
            return _checked_parameters(params, _coconut_case_rest_7, star)  #395 (line in Coconut source)


        # Rules:


        raise _coconut.NotImplementedError  #380 (line in Coconut source)
else:  #380 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    @_coconut_match_params('2 params, rest, star', {"params": '_coconut.typing.Sequence[Parameter[SrcSpan]]', "rest": '_coconut.typing.Sequence[Parameter[SrcSpan]]', "star": 'bool', "return": '_coconut.typing.Sequence[Parameter[SrcSpan]]'})  #380 (line in Coconut source)
    def _checked_parameters(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #380 (line in Coconut source)
        """Whether there was a * before is the last argument."""  #380 (line in Coconut source)
        while True:  #380 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #380 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #380 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #380 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #380 (line in Coconut source)
            if not TYPE_CHECKING:  #380 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_sentinel  #380 (line in Coconut source)
            if not _coconut_match_check_12:  #387 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("params" not in _coconut_match_kwargs):  #387 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_args[0]  #387 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1]  #387 (line in Coconut source)
                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                        _coconut_match_check_12 = True  #387 (line in Coconut source)
                _coconut_match_temp_70 = False  #387 (line in Coconut source)
                _coconut_match_temp_71 = False  #387 (line in Coconut source)
                if _coconut_match_check_12:  #387 (line in Coconut source)
                    _coconut_match_check_12 = False  #387 (line in Coconut source)
                    if not _coconut_match_check_12:  #387 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_69, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_69) == 0):  #387 (line in Coconut source)
                            _coconut_match_check_12 = True  #387 (line in Coconut source)
                        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #387 (line in Coconut source)
                            _coconut_match_temp_70 = True  #387 (line in Coconut source)

                    if not _coconut_match_check_12:  #387 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_69  #387 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_72, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_72) == 1):  #387 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut_match_temp_72[0]  #387 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_73, VarArgsKeyword if TYPE_CHECKING or _coconut_type(VarArgsKeyword) is _coconut_type else _coconut_checkable(VarArgsKeyword)):  #387 (line in Coconut source)
                                _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_73, VarArgsKeyword, 'VarArgsKeyword', 3)  # type: _coconut_matched_fields  #387 (line in Coconut source)
                                if _coconut_match_temp_68 is not None:  #387 (line in Coconut source)
                                    _coconut_match_check_12 = True  #387 (line in Coconut source)
                        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types)):  #387 (line in Coconut source)
                            _coconut_match_temp_71 = True  #387 (line in Coconut source)

                if _coconut_match_check_12:  #387 (line in Coconut source)
                    params = _coconut_match_set_name_params  #387 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (_coconut_match_temp_70 or _coconut_match_temp_71):  #387 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(params, [] | [VarArgsKeyword(_, _, _)], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #387 (line in Coconut source)

                    return params  #387 (line in Coconut source)

            if not _coconut_match_check_12:  #388 (line in Coconut source)
                if _coconut_match_args_len == 3:  #388 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1]  #388 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_74, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_74) >= 2):  #388 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_temp_74[0]  #388 (line in Coconut source)
                        _coconut_match_set_name_param = _coconut_match_temp_74[1]  #388 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_68 is _coconut_match_temp_75 or _coconut.isinstance(_coconut_match_temp_75, VarArgsKeyword if TYPE_CHECKING or _coconut_type(VarArgsKeyword) is _coconut_type else _coconut_checkable(VarArgsKeyword))):  #388 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, VarArgsKeyword, 'VarArgsKeyword', 3) if TYPE_CHECKING or _coconut_match_temp_68 is not _coconut_match_temp_75 else _coconut_match_temp_75  # type: _coconut_matched_fields  #388 (line in Coconut source)
                            if _coconut_match_temp_76 is not None:  #388 (line in Coconut source)
                                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                                    _coconut_match_check_12 = True  #388 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #388 (line in Coconut source)
                                _coconut_match_check_12 = None  #388 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_75, VarArgsKeyword, 'VarArgsKeyword', 3, ())  #388 (line in Coconut source)
                if _coconut_match_check_12:  #388 (line in Coconut source)
                    param = _coconut_match_set_name_param  #388 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #388 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [VarArgsKeyword(_, _, _), param] + _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #388 (line in Coconut source)

                    return _coconut_tail_call_of(spanError)(  #388 (line in Coconut source)
                        param, "a **parameter must not be followed by any other parameters")  #389 (line in Coconut source)

            if not _coconut_match_check_12:  #391 (line in Coconut source)
                if not TYPE_CHECKING:  #391 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #391 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #391 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("params" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("star" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_args[0]  #391 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_args[1]  #391 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("star")  #391 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_77, _coconut.list) or _coconut.isinstance(_coconut_match_temp_77, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_77, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_77) >= 1):  #391 (line in Coconut source)
                            _coconut_match_set_name_param = _coconut_match_temp_77[0]  #391 (line in Coconut source)
                            _coconut_match_temp_79 = _coconut_match_temp_77[0]  #391 (line in Coconut source)
                            _coconut_match_set_name_star = _coconut_match_temp_78  #391 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut.list(_coconut_match_temp_77)[1:]  #391 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_80  #391 (line in Coconut source)
                            if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                _coconut_match_check_12 = True  #391 (line in Coconut source)
                    if _coconut_match_check_12:  #391 (line in Coconut source)
                        _coconut_match_check_12 = False  #391 (line in Coconut source)
                        if not _coconut_match_check_12:  #391 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_79, EndPositional if TYPE_CHECKING or _coconut_type(EndPositional) is _coconut_type else _coconut_checkable(EndPositional)):  #391 (line in Coconut source)
                                _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_79, EndPositional, 'EndPositional', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
                                if _coconut_match_temp_81 is not None:  #391 (line in Coconut source)
                                    _coconut_match_check_12 = True  #391 (line in Coconut source)

                        if not _coconut_match_check_12:  #391 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut_match_temp_79  #391 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_82, VarArgsPos if TYPE_CHECKING or _coconut_type(VarArgsPos) is _coconut_type else _coconut_checkable(VarArgsPos)):  #391 (line in Coconut source)
                                _coconut_match_temp_83 = _coconut_match_fields(_coconut_match_temp_82, VarArgsPos, 'VarArgsPos', 3)  # type: _coconut_matched_fields  #391 (line in Coconut source)
                                if _coconut_match_temp_83 is not None:  #391 (line in Coconut source)
                                    _coconut_match_check_12 = True  #391 (line in Coconut source)

                    if _coconut_match_check_12:  #391 (line in Coconut source)
                        params = _coconut_match_set_name_params  #391 (line in Coconut source)
                        param = _coconut_match_set_name_param  #391 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #391 (line in Coconut source)
                        star = _coconut_match_set_name_star  #391 (line in Coconut source)
                        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_77, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_77, _coconut.str_like_types)):  #391 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(params, [(EndPositional(_) | VarArgsPos(_, _, _)) as param] + rest, star)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)

                        if star:  #392 (line in Coconut source)
                            return _coconut_tail_call_of(spanError)(param, "there must not be two *parameters in a parameter list")  #392 (line in Coconut source)
                        try:  #393 (line in Coconut source)
                            _coconut_tre_check_0 = _checked_parameters is _coconut_recursive_func_1  #393 (line in Coconut source)
                        except _coconut.NameError:  #393 (line in Coconut source)
                            _coconut_tre_check_0 = False  #393 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #393 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (params, rest, True,), {}  #391 (line in Coconut source)
                            continue  #391 (line in Coconut source)
                        else:  #393 (line in Coconut source)
                            return _coconut_tail_call_of(_checked_parameters)(params, rest, True)  #393 (line in Coconut source)


            if not _coconut_match_check_12:  #395 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #395 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #395 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("params" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("star" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_args[0]  #395 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_args[1]  #395 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("star")  #395 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_84, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_84) >= 1):  #395 (line in Coconut source)
                            _coconut_match_set_name_star = _coconut_match_temp_85  #395 (line in Coconut source)
                            _coconut_match_temp_86 = _coconut.list(_coconut_match_temp_84)[1:]  #395 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_86  #395 (line in Coconut source)
                            if not _coconut_match_kwargs:  #395 (line in Coconut source)
                                _coconut_match_check_12 = True  #395 (line in Coconut source)
                    if _coconut_match_check_12:  #395 (line in Coconut source)
                        params = _coconut_match_set_name_params  #395 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #395 (line in Coconut source)
                        star = _coconut_match_set_name_star  #395 (line in Coconut source)
                        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types)):  #395 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(params, [_] + rest, star)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #395 (line in Coconut source)

                        try:  #395 (line in Coconut source)
                            _coconut_tre_check_0 = _checked_parameters is _coconut_recursive_func_1  #395 (line in Coconut source)
                        except _coconut.NameError:  #395 (line in Coconut source)
                            _coconut_tre_check_0 = False  #395 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #395 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (params, rest, star,), {}  #395 (line in Coconut source)
                            continue  #395 (line in Coconut source)
                        else:  #395 (line in Coconut source)
                            return _coconut_tail_call_of(_checked_parameters)(params, rest, star)  #395 (line in Coconut source)







            if not _coconut_match_check_12:  #380 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _checked_parameters', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_4)  #380 (line in Coconut source)
            return None  #380 (line in Coconut source)

    _coconut_recursive_func_1 = _checked_parameters  #380 (line in Coconut source)



def _first(x: T.Any, *_rest: T.Any) -> T.Any:  #401 (line in Coconut source)
    return x  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #401 (line in Coconut source)


def _second(_first_one: T.Any, x: T.Any, *_rest: T.Any) -> T.Any:  #404 (line in Coconut source)
    return x  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_second)  #404 (line in Coconut source)


def _append(xs: _coconut.typing.Sequence[T.Any], *rest: T.Any) -> T.List[T.Any]:  #407 (line in Coconut source)
    return [*xs, rest[-1]]  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #407 (line in Coconut source)


def _single(x: T.Any) -> T.List[T.Any]:  #410 (line in Coconut source)
    return [x,]  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #410 (line in Coconut source)


def _nothing_there() -> T.List[T.Any]:  #413 (line in Coconut source)
    return []  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_there)  #413 (line in Coconut source)


def _operator(make: _coconut.typing.Callable[[SrcSpan], T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #416 (line in Coconut source)
    return lambda *tokens: make(  #416 (line in Coconut source)
        getSpan(tokens))  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator)  #416 (line in Coconut source)


def operators(names: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], T.Any]]) -> T.List[(_coconut.typing.Tuple[str, _coconut.typing.Callable[..., T.Any]])]:  #421 (line in Coconut source)
    """The cases of a rule that are operators, which only hold where they are."""  #422 (line in Coconut source)
    return [(name, _operator(make)) for name, make in names.items()]  #423 (line in Coconut source)


#: Rules with parameters, and those that Python 2 and 3 share.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(operators)  #421 (line in Coconut source)


commonRules: Rules = {  #427 (line in Coconut source)
    "opt(p)": [("", lambda: nothing), ("p", Just)],  #428 (line in Coconut source)
    "many1(p)": [("p", _single), ("many1(p) p", _append)],  #429 (line in Coconut source)
    "many0(p)": [("", _nothing_there), ("many1(p)", ident)],  #430 (line in Coconut source)
    "sepBy(p, sep)": [("p", _single), ("sepBy(p, sep) sep p", _append)],  #431 (line in Coconut source)
    "sepOptEndBy(p, sep)": [("sepBy(p, sep)", ident), ("sepBy(p, sep) sep", _first)],  #432 (line in Coconut source)
    "more(p)": [("", _nothing_there), ("more(p) COMMA p", _append)],  #433 (line in Coconut source)
    "after(p, q)": [("p q", _second),],  #434 (line in Coconut source)
    "pair(p, q)": [("p q", (_coconut_comma_op)),],  #435 (line in Coconut source)
    "one_of(p, q)": [("p", ident), ("q", ident)],  #436 (line in Coconut source)
    "opt_comma": [("", lambda: None), ("COMMA", ident)],  #437 (line in Coconut source)
    "name": [("NAME", lambda t: Ident(t.token_literal, getSpan(t))),],  #438 (line in Coconut source)
    "dotted_name": [("sepBy(name, DOT)", ident),],  #439 (line in Coconut source)
    # Files:
    "single_input": [  #441 (line in Coconut source)
        ("", _nothing_there),  #442 (line in Coconut source)
        ("'NEWLINE'", _nothing_there),  #443 (line in Coconut source)
        ("simple_stmt", ident),  #444 (line in Coconut source)
        ("compound_stmt", _single)],  #445 (line in Coconut source)
    "file_input": [("many0(line)", lambda lines: Module([*flatten(lines),])),],  #447 (line in Coconut source)
    "line": [("'NEWLINE'", _nothing_there), ("stmt", ident)],  #448 (line in Coconut source)
    "eval_input": [("testlist many0(NEWLINE)", _first),],  #449 (line in Coconut source)
    # Statements:
    "stmt": [("simple_stmt", ident), ("compound_stmt", _single)],  #451 (line in Coconut source)
    "simple_stmt": [("sepBy(small_stmt, SEMI) opt(SEMI) 'NEWLINE'", _first),],  #452 (line in Coconut source)
    "suite": [  #453 (line in Coconut source)
        ("simple_stmt", ident),  #454 (line in Coconut source)
        ("'INDENT' many1(stmt) 'DEDENT'", lambda stmts: [*flatten(stmts),])],  #455 (line in Coconut source)
    "opt_paren_arg_list": [("", _nothing_there), ("paren_arg_list", _coconut.operator.itemgetter((0)))],  #457 (line in Coconut source)
    "paren_arg_list": [("LPAR optional_arg_list RPAR", makeCall),],  #458 (line in Coconut source)
    "decorator": [(  #459 (line in Coconut source)
            "AT dotted_name opt(paren_arg_list) 'NEWLINE'",  #461 (line in Coconut source)
            lambda at_sign, name, args: Decorator(  #462 (line in Coconut source)
                name, args.__fmap__(_coconut.operator.itemgetter((0))), spans(at_sign, name, args.__fmap__(_coconut.operator.itemgetter((1)))))),],  #463 (line in Coconut source)
    "decorated": [  #467 (line in Coconut source)
        ("many1(decorator) definition", lambda ds, x: Decorated(ds, x, spanning(ds, x))),],  #468 (line in Coconut source)
    "expr_stmt": [  #470 (line in Coconut source)
        ("assigned many0(after(EQUAL, value))", makeNormalAssignment),  #471 (line in Coconut source)
        ("assigned pair(augassign, yield_or_test_list)", makeAugAssignment)],  #472 (line in Coconut source)
    "yield_or_test_list": [("yield_expr", ident), ("testlist", ident)],  #474 (line in Coconut source)
    "del_stmt": [("del exprlist", lambda t, xs: Delete(xs, spanning(t, xs))),],  #475 (line in Coconut source)
    "pass_stmt": [("pass", lambda t: Pass(getSpan(t))),],  #476 (line in Coconut source)
    "flow_stmt": [  #477 (line in Coconut source)
        ("break", lambda t: Break(getSpan(t))),  #478 (line in Coconut source)
        ("continue", lambda t: Continue(getSpan(t))),  #479 (line in Coconut source)
        ("return_stmt", ident),  #480 (line in Coconut source)
        ("raise_stmt", ident),  #481 (line in Coconut source)
        ("yield_expr", lambda e: StmtExpr(e, getSpan(e)))],  #482 (line in Coconut source)
    "import_stmt": [  #484 (line in Coconut source)
        ("import sepBy(dotted_as_name, COMMA)", lambda t, xs: Import(xs, spanning(t, xs))), (  #485 (line in Coconut source)
            "from import_module 'import' star_or_as_names",  #487 (line in Coconut source)
            lambda t, source, xs: FromImport(source, xs, spanning(t, xs)))],  #488 (line in Coconut source)
    "import_module": [  #491 (line in Coconut source)
        ("dotted_name", lambda name: makeRelative([], Just(name))),  #492 (line in Coconut source)
        ("many1(dots)", lambda ts: makeRelative(ts, nothing)),  #493 (line in Coconut source)
        ("many1(dots) dotted_name", lambda ts, name: makeRelative(ts, Just(name)))],  #494 (line in Coconut source)
    "star_or_as_names": [  #496 (line in Coconut source)
        ("STAR", lambda t: ImportEverything(getSpan(t))),  #497 (line in Coconut source)
        ("LPAR import_as_names RPAR", lambda _open, xs, _close: xs),  #498 (line in Coconut source)
        ("import_as_names", ident)],  #499 (line in Coconut source)
    "import_as_name": [("name opt_as_name", lambda x, y: FromItem(x, y, spanning(x, y))),],  #501 (line in Coconut source)
    "dotted_as_name": [  #502 (line in Coconut source)
        ("dotted_name opt_as_name", lambda x, y: ImportItem(x, y, spanning(x, y))),],  #503 (line in Coconut source)
    "opt_as_name": [("opt(after(as, name))", ident),],  #505 (line in Coconut source)
    "import_as_names": [  #506 (line in Coconut source)
        ("sepOptEndBy(import_as_name, COMMA)", lambda xs: FromItems(xs, getSpan(xs))),],  #507 (line in Coconut source)
    "global_stmt": [  #509 (line in Coconut source)
        ("global sepBy(name, COMMA)", lambda t, xs: Global(xs, spanning(t, xs))),],  #510 (line in Coconut source)
    "assert_stmt": [  #512 (line in Coconut source)
        ("assert sepBy(test, COMMA)", lambda t, xs: Assert(xs, spanning(t, xs))),],  #513 (line in Coconut source)
    "if_stmt": [(  #515 (line in Coconut source)
            "if cond 'COLON' suite many0(elif_clause) optional_else",  #517 (line in Coconut source)
            lambda t, e, body, guards, otherwise: Conditional(  #518 (line in Coconut source)
                [(e, body), *guards], otherwise, spans(t, body, guards, otherwise))),],  #519 (line in Coconut source)
    "elif_clause": [("'elif' cond 'COLON' suite", (_coconut_comma_op)),],  #523 (line in Coconut source)
    "optional_else": [("", _nothing_there), ("'else' 'COLON' suite", ident)],  #524 (line in Coconut source)
    "while_stmt": [(  #525 (line in Coconut source)
            "while cond 'COLON' suite optional_else",  #527 (line in Coconut source)
            lambda t, e, body, otherwise: While(  #528 (line in Coconut source)
                e, body, otherwise, spans(t, body, otherwise))),],  #529 (line in Coconut source)
    "for_stmt": [(  #533 (line in Coconut source)
            "for exprlist 'in' iterated 'COLON' suite optional_else",  #535 (line in Coconut source)
            lambda t, xs, e, body, otherwise: For(  #536 (line in Coconut source)
                xs, e, body, otherwise, spans(t, body, otherwise))),],  #537 (line in Coconut source)
    "try_stmt": [(  #541 (line in Coconut source)
            "try 'COLON' suite many1(handler) optional_else optional_finally",  #543 (line in Coconut source)
            lambda t, body, handlers, otherwise, final: Try(  #544 (line in Coconut source)
                body, handlers, otherwise, final, spans(t, handlers, otherwise, final))), (  #545 (line in Coconut source)
            "try 'COLON' suite 'finally' 'COLON' suite",  #549 (line in Coconut source)
            lambda t, body, final: Try(body, [], [], final, spanning(t, final)))],  #550 (line in Coconut source)
    "optional_finally": [("", _nothing_there), ("'finally' 'COLON' suite", ident)],  #553 (line in Coconut source)
    "handler": [  #554 (line in Coconut source)
        ("except_clause 'COLON' suite", lambda x, body: Handler(x, body, spanning(x, body))),],  #555 (line in Coconut source)
    "with_stmt": [(  #557 (line in Coconut source)
            "with sepOptEndBy(with_item, COMMA) 'COLON' suite",  #559 (line in Coconut source)
            lambda t, items, body: With(items, body, spanning(t, body))),],  #560 (line in Coconut source)
    "with_item": [("pair(test, opt(after(as, expr)))", ident),],  #563 (line in Coconut source)
    "classdef": [(  #564 (line in Coconut source)
            "class name class_arguments 'COLON' suite",  #566 (line in Coconut source)
            lambda t, name, args, body: Class(name, args, body, spanning(t, body))),],  #567 (line in Coconut source)
    # Expressions:
    "test": [("or_test opt(test_if_cond)", makeConditionalExpr), ("lambdef", ident)],  #571 (line in Coconut source)
    "test_if_cond": [("'if' or_test 'else' test", (_coconut_comma_op)),],  #572 (line in Coconut source)
    "lambdef": [(  #573 (line in Coconut source)
            "lambda opt_varargslist 'COLON' test",  #575 (line in Coconut source)
            lambda t, params, e: Lambda(params, e, spanning(t, e))),],  #576 (line in Coconut source)
    "opt_varargslist": [("", _nothing_there), ("varargslist", ident)],  #579 (line in Coconut source)
    "varargslist": [("sepOptEndBy(varargs_param, COMMA)", checkParameters),],  #580 (line in Coconut source)
    "optional_default": [("opt(after(EQUAL, test))", ident),],  #581 (line in Coconut source)
    "or_test": [("and_test many0(pair(or_op, and_test))", makeBinOp),],  #582 (line in Coconut source)
    "or_op": operators({"or": Or}),  #583 (line in Coconut source)
    "and_test": [("not_test many0(pair(and_op, not_test))", makeBinOp),],  #584 (line in Coconut source)
    "and_op": operators({"and": And}),  #585 (line in Coconut source)
    "not_test": [  #586 (line in Coconut source)
        ("not not_test", lambda t, e: UnaryOp(Not(getSpan(t)), e, spanning(t, e))),  #587 (line in Coconut source)
        ("comparison", ident)],  #588 (line in Coconut source)
    "comparison": [("expr many0(pair(comp_op, expr))", makeBinOp),],  #590 (line in Coconut source)
    "expr": [("xor_expr many0(pair(bar_op, xor_expr))", makeBinOp),],  #591 (line in Coconut source)
    "bar_op": operators({"VBAR": BinaryOr}),  #592 (line in Coconut source)
    "xor_expr": [("and_expr many0(pair(hat_op, and_expr))", makeBinOp),],  #593 (line in Coconut source)
    "hat_op": operators({"CIRCUMFLEX": Xor}),  #594 (line in Coconut source)
    "and_expr": [("shift_expr many0(pair(ampersand, shift_expr))", makeBinOp),],  #595 (line in Coconut source)
    "ampersand": operators({"AMPER": BinaryAnd}),  #596 (line in Coconut source)
    "shift_expr": [("arith_expr many0(pair(shift_op, arith_expr))", makeBinOp),],  #597 (line in Coconut source)
    "shift_op": operators({"LEFTSHIFT": ShiftLeft, "RIGHTSHIFT": ShiftRight}),  #598 (line in Coconut source)
    "arith_expr": [("term many0(pair(arith_op, term))", makeBinOp),],  #599 (line in Coconut source)
    "arith_op": operators({"PLUS": Plus, "MINUS": Minus}),  #600 (line in Coconut source)
    "term": [("factor many0(pair(mult_div_mod_op, factor))", makeBinOp),],  #601 (line in Coconut source)
    "factor": [(  #602 (line in Coconut source)
            "one_of(arith_op, tilde_op) factor",  #604 (line in Coconut source)
            lambda op, e: UnaryOp(op, e, spanning(op, e))),  #605 (line in Coconut source)
        ("power", ident)],  #607 (line in Coconut source)
    "tilde_op": operators({"TILDE": Invert}),  #609 (line in Coconut source)
    "power": [  #610 (line in Coconut source)
        ("primary", ident),  #611 (line in Coconut source)
        ("primary pair(exponent_op, factor)", lambda e, x: makeBinOp(e, [x,]))],  #612 (line in Coconut source)
    "exponent_op": operators({"DOUBLESTAR": Exponent}),  #614 (line in Coconut source)
    "atom": [  #615 (line in Coconut source)
        ("LPAR RPAR", lambda t1, t2: Tuple([], spanning(t1, t2))),  #616 (line in Coconut source)
        ("LPAR yield_expr RPAR", makeParenOrGenerator),  #617 (line in Coconut source)
        ("LPAR testlist_comp RPAR", makeParenOrGenerator),  #618 (line in Coconut source)
        ("LSQB RSQB", lambda t1, t2: List([], spanning(t1, t2))),  #619 (line in Coconut source)
        ("LSQB list_contents RSQB", makeListForm),  #620 (line in Coconut source)
        ("LBRACE RBRACE", lambda t1, t2: Dictionary([], spanning(t1, t2))),  #621 (line in Coconut source)
        ("LBRACE dictorsetmaker RBRACE", lambda t1, make, t2: make(spanning(t1, t2))),  #622 (line in Coconut source)
        ("name", lambda x: Var(x, getSpan(x))),  #623 (line in Coconut source)
        ("INTEGER", lambda t: Int(t.token_integer, t.token_literal, getSpan(t))),  #624 (line in Coconut source)
        ("FLOAT", lambda t: Float(t.token_double, t.token_literal, getSpan(t))),  #625 (line in Coconut source)
        ("IMAGINARY", lambda t: Imaginary(t.token_double, t.token_literal, getSpan(t))),  #626 (line in Coconut source)
        ("many1(STRING)", lambda ts: Strings([t.token_literal for t in ts], getSpan(ts))), (  #627 (line in Coconut source)
            "many1(BYTESTRING)",  #629 (line in Coconut source)
            lambda ts: ByteStrings([t.token_literal for t in ts], getSpan(ts))), (  #630 (line in Coconut source)
            "many1(UNICODESTRING)",  #633 (line in Coconut source)
            lambda ts: UnicodeStrings([t.token_literal for t in ts], getSpan(ts)))],  #634 (line in Coconut source)
    "trailer": [  #637 (line in Coconut source)
        ("paren_arg_list", trailerCall),  #638 (line in Coconut source)
        ("LSQB subscriptlist RSQB", trailerSubscript),  #639 (line in Coconut source)
        ("DOT name", trailerDot)],  #640 (line in Coconut source)
    "subscriptlist": [("sepBy(subscript, COMMA) opt_comma", (_coconut_comma_op)),],  #642 (line in Coconut source)
    "slice": [(  #643 (line in Coconut source)
            "opt(test) COLON opt(test) opt(sliceop)",  #645 (line in Coconut source)
            lambda x, t, y, z: SliceProper(x, y, z, spans(x, t, y, z))),],  #646 (line in Coconut source)
    "sliceop": [("'COLON' opt(test)", ident),],  #649 (line in Coconut source)
    "testlist": [("sepBy(test, COMMA) opt_comma", makeTupleOrExpr),],  #650 (line in Coconut source)
    "dict_mapping": [("test 'COLON' test", DictMappingPair),],  #651 (line in Coconut source)
    "optional_arg_list": [("", _nothing_there), ("arglist", ident)],  #652 (line in Coconut source)
    "argument": [  #653 (line in Coconut source)
        ("name 'EQUAL' test", lambda x, e: ArgKeyword(x, e, spanning(x, e))),  #654 (line in Coconut source)
        ("named_test", lambda e: ArgExpr(e, getSpan(e))), (  #655 (line in Coconut source)
            "named_test comp_for",  #657 (line in Coconut source)
            lambda e, c: ArgExpr(  #658 (line in Coconut source)
                Generator(makeComprehension(e, c), spanning(e, c)), spanning(e, c))),  #659 (line in Coconut source)
        ("STAR test", lambda t, e: ArgVarArgsPos(e, spanning(t, e))),  #662 (line in Coconut source)
        ("DOUBLESTAR test", lambda t, e: ArgVarArgsKeyword(e, spanning(t, e)))],  #663 (line in Coconut source)
    "comp_iter": [  #665 (line in Coconut source)
        ("comp_for", lambda x: IterFor(x, getSpan(x))),  #666 (line in Coconut source)
        ("comp_if", lambda x: IterIf(x, getSpan(x)))],  #667 (line in Coconut source)
    "comp_if": [  #669 (line in Coconut source)
        ("if test_no_cond opt(comp_iter)", lambda t, e, x: CompIf(e, x, spans(t, e, x))),],  #670 (line in Coconut source)
    "yield_expr": [("yield opt(yieldarg)", lambda t, x: Yield(x, spanning(t, x))),]}  #672 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)

#: The operators that both have.
commonComparisons: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Op[SrcSpan]]] = {  #676 (line in Coconut source)
    "LESS": LessThan, "GREATER": GreaterThan, "EQEQUAL": Equality,  #677 (line in Coconut source)
    "GREATEREQUAL": GreaterThanEquals,  #678 (line in Coconut source)
    "LESSEQUAL": LessThanEquals,  #679 (line in Coconut source)
    "NOTEQUAL": NotEquals,  #680 (line in Coconut source)
    "in": In, "not in": NotIn, "is": Is, "is not": IsNot}  #681 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #676 (line in Coconut source)
commonProducts: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], Op[SrcSpan]]] = {  #683 (line in Coconut source)
    "STAR": Multiply, "SLASH": Divide, "PERCENT": Modulo, "DOUBLESLASH": FloorDivide}  #684 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #683 (line in Coconut source)
commonAssignments: T.Mapping[str, _coconut.typing.Callable[[SrcSpan], AssignOp[SrcSpan]]] = {  #686 (line in Coconut source)
    "PLUSEQUAL": PlusAssign, "MINEQUAL": MinusAssign, "STAREQUAL": MultAssign,  #687 (line in Coconut source)
    "SLASHEQUAL": DivAssign, "PERCENTEQUAL": ModAssign, "DOUBLESTAREQUAL": PowAssign,  #688 (line in Coconut source)
    "AMPEREQUAL": BinAndAssign,  #689 (line in Coconut source)
    "VBAREQUAL": BinOrAssign,  #690 (line in Coconut source)
    "CIRCUMFLEXEQUAL": BinXorAssign,  #691 (line in Coconut source)
    "LEFTSHIFTEQUAL": LeftShiftAssign, "RIGHTSHIFTEQUAL": RightShiftAssign,  #692 (line in Coconut source)
    "DOUBLESLASHEQUAL": FloorDivAssign}  #693 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #686 (line in Coconut source)


def alternatives(*names: str) -> T.List[(_coconut.typing.Tuple[str, _coconut.typing.Callable[[T.Any], T.Any]])]:  #697 (line in Coconut source)
    """The cases of a rule that's one of some others."""  #698 (line in Coconut source)
    return [(name, ident) for name in names]  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternatives)  #697 (line in Coconut source)


def makeExprList(es: _coconut.typing.Sequence[E], comma: _coconut.typing.Optional[Token]) -> _coconut.typing.Sequence[E]:  #702 (line in Coconut source)
    """What's after for or del, which is a tuple if there's a comma after the only one."""  #703 (line in Coconut source)
    return [makeTupleOrExpr(es, comma),] if len(es) == 1 else es  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeExprList)  #702 (line in Coconut source)


__all__ = [  #707 (line in Coconut source)
    "addTrailer",  #708 (line in Coconut source)
    "alternatives",  #709 (line in Coconut source)
    "checkArguments",  #710 (line in Coconut source)
    "checkParameters",  #711 (line in Coconut source)
    "commonAssignments",  #712 (line in Coconut source)
    "commonComparisons",  #713 (line in Coconut source)
    "commonProducts",  #714 (line in Coconut source)
    "commonRules",  #715 (line in Coconut source)
    "E",  #716 (line in Coconut source)
    "makeAnnAssignment",  #717 (line in Coconut source)
    "makeAugAssignment",  #718 (line in Coconut source)
    "makeBinOp",  #719 (line in Coconut source)
    "makeCall",  #720 (line in Coconut source)
    "makeComprehension",  #721 (line in Coconut source)
    "makeConditionalExpr",  #722 (line in Coconut source)
    "makeDictionary",  #723 (line in Coconut source)
    "makeExprList",  #724 (line in Coconut source)
    "makeListForm",  #725 (line in Coconut source)
    "makeNormalAssignment",  #726 (line in Coconut source)
    "makeParam",  #727 (line in Coconut source)
    "makeParenOrGenerator",  #728 (line in Coconut source)
    "makeParser",  #729 (line in Coconut source)
    "makeRelative",  #730 (line in Coconut source)
    "makeSet",  #731 (line in Coconut source)
    "makeStarParam",  #732 (line in Coconut source)
    "makeStarStarParam",  #733 (line in Coconut source)
    "makeTupleOrExpr",  #734 (line in Coconut source)
    "makeTupleParam",  #735 (line in Coconut source)
    "operators",  #736 (line in Coconut source)
    "parseWith",  #737 (line in Coconut source)
    "spanError",  #738 (line in Coconut source)
    "spans",  #739 (line in Coconut source)
    "trailerCall",  #740 (line in Coconut source)
    "trailerDot",  #741 (line in Coconut source)
    "trailerSubscript"]  #742 (line in Coconut source)
