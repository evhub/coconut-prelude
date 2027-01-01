#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8d59e782

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Trifecta/Token.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Trifecta.Token: numbers, strings, symbols, and names, with the space
after them (the parts of the parsers package about tokens, for trifecta's
parsers).

    commaSep(brackets(natural)) parses [1], [ 2 ]
    reserve(haskellIdents, "let")

What counts as space is whatever skips some of it, which withSomeSpace changes
for a whole parser. With comments, for example:

    withSomeSpace(buildSomeSpaceParser(skipSome(space), haskellCommentStyle), p)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #19 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #19 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #19 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import either  #20 (line in Coconut source)
from prelude.Control.Applicative import optional  #21 (line in Coconut source)
from prelude.Control.Monad.Combinators import between  #22 (line in Coconut source)
from prelude.Control.Monad.Combinators import choice  #22 (line in Coconut source)
from prelude.Control.Monad.Combinators import option  #22 (line in Coconut source)
from prelude.Control.Monad.Combinators import sepBy  #22 (line in Coconut source)
from prelude.Control.Monad.Combinators import sepBy1  #22 (line in Coconut source)
from prelude.Control.Monad.Combinators import skipMany  #22 (line in Coconut source)
from prelude.Control.Monad.Combinators import skipSome  #22 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #25 (line in Coconut source)
from prelude.Data.Scientific import scientific as _scientific  #25 (line in Coconut source)
from prelude.Data.Scientific import toRealFloat  #25 (line in Coconut source)
from prelude.Text.Trifecta.Parser import Parser  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import _Space  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import _WithSpace  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import alphaNum  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import char  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import digit  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import hexDigit  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import lazy  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import letter  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import noneOf  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import notFollowedBy  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import octDigit  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import oneOf  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import raiseErr  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import satisfy  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import space  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import string  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import try_  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import unexpected  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import upper  #26 (line in Coconut source)
from prelude.Text.Trifecta.Parser import _coconut_op_U3c_U3f_U3e  #26 (line in Coconut source)
from prelude.Text.Trifecta.Result import Err  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _some(p: Parser[T.Any]) -> Parser[T.List[T.Any]]:  #34 (line in Coconut source)
    return _coconut_tail_call_of(p.__some__)()  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #34 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _many(p: Parser[T.Any]) -> Parser[T.List[T.Any]]:  #37 (line in Coconut source)
    return _coconut_tail_call_of(p.__many__)()  #37 (line in Coconut source)


# Space:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_many)  #37 (line in Coconut source)


someSpace: Parser[T.Any] = Parser(_Space())  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
whiteSpace: Parser[T.Any] = (_coconut_op_U3c_U7c_U3e)(someSpace, pure(()))  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def token(p: Parser[_coconut_typevar_A_0]) -> Parser[_coconut_typevar_A_0]:  #47 (line in Coconut source)
    """
    token :: TokenParsing m => m a -> m a
    -- p, and the space after it
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))(p, whiteSpace)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #47 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def withSomeSpace(skip: Parser[T.Any], p: Parser[_coconut_typevar_A_1]) -> Parser[_coconut_typevar_A_1]:  #55 (line in Coconut source)
    """
    class TokenParsing m where { someSpace :: m () }
    -- p with another parser for the space after tokens, which has to fail if
    --  there isn't any
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(Parser)(_WithSpace(skip, p))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSomeSpace)  #55 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def unspaced(p: Parser[_coconut_typevar_A_2]) -> Parser[_coconut_typevar_A_2]:  #64 (line in Coconut source)
    """
    runUnspaced :: Unspaced m a -> m a
    -- tokens without any space after them
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(withSomeSpace)(raiseErr(Err()), p)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unspaced)  #64 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def unlined(p: Parser[_coconut_typevar_A_3]) -> Parser[_coconut_typevar_A_3]:  #72 (line in Coconut source)
    """
    runUnlined :: Unlined m a -> m a
    -- tokens that leave the end of their line alone
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(withSomeSpace)(skipMany(satisfy(lambda c: c != "\n" and c.isspace())), p)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlined)  #72 (line in Coconut source)


class CommentStyle(_coconut.NamedTuple("CommentStyle", [("commentStart", 'str'), ("commentEnd", 'str'), ("commentLine", 'str'), ("commentNesting", 'bool')])):  #80 (line in Coconut source)
    """
    data CommentStyle = CommentStyle
      { _commentStart   :: String
      , _commentEnd     :: String
      , _commentLine    :: String
      , _commentNesting :: Bool
      }
    """  #93 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('commentStart', 'commentEnd', 'commentLine', 'commentNesting')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        commentStart: str  #80 (line in Coconut source)
        commentEnd: str  #80 (line in Coconut source)
        commentLine: str  #80 (line in Coconut source)
        commentNesting: bool  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commentStart, commentEnd, commentLine, commentNesting,) = _coconut.data_field_getters(4)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    def __new__(cls,  #80 (line in Coconut source)
        commentStart: str="",  #81 (line in Coconut source)
        commentEnd: str="",  #82 (line in Coconut source)
        commentLine: str="",  #83 (line in Coconut source)
        commentNesting: bool=True):  #84 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (commentStart, commentEnd, commentLine, commentNesting))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #80 (line in Coconut source)
        _field_defaults = {"commentStart": __new__.__defaults__[0], "commentEnd": __new__.__defaults__[1], "commentLine": __new__.__defaults__[2], "commentNesting": __new__.__defaults__[3]}  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commentStart', 'commentEnd', 'commentLine', 'commentNesting'))  #80 (line in Coconut source)

emptyCommentStyle = CommentStyle()  #96 (line in Coconut source)
javaCommentStyle = CommentStyle("/*", "*/", "//", False)  #97 (line in Coconut source)
scalaCommentStyle = CommentStyle("/*", "*/", "//", True)  #98 (line in Coconut source)
haskellCommentStyle = CommentStyle("{-", "-}", "--", True)  #99 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def buildSomeSpaceParser(  #102 (line in Coconut source)
    simpleSpace: Parser[T.Any],  #103 (line in Coconut source)
    style: CommentStyle  #104 (line in Coconut source)
    ) -> Parser[Unit]:  #105 (line in Coconut source)
    """
    buildSomeSpaceParser :: CharParsing m => m () -> CommentStyle -> m ()
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(skipSome)((_coconut_op_U3c_U3f_U3e)(choice([  #109 (line in Coconut source)
        simpleSpace,  #110 (line in Coconut source)
        *([(_coconut_op_U2a_U3e)(try_(string(style.commentLine)), skipMany(satisfy((_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ()))))),]  #111 (line in Coconut source)
          if style.commentLine else []),  #112 (line in Coconut source)
        *([_comment(style),] if style.commentStart else [])]),  #113 (line in Coconut source)
        ""))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildSomeSpaceParser)  #102 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _comment(style: CommentStyle) -> Parser[Unit]:  #117 (line in Coconut source)
    _coconut_where_ends_0 = style.commentEnd + style.commentStart  #119 (line in Coconut source)
    _coconut_where_part_0 = choice([  #120 (line in Coconut source)
        *([lazy(lambda: _comment(style)),] if style.commentNesting else []),  #121 (line in Coconut source)
        skipSome(noneOf(_coconut_where_ends_0)),  #122 (line in Coconut source)
        oneOf(_coconut_where_ends_0)])  #123 (line in Coconut source)
    _coconut_where_inside_0 = ((_coconut_op_U3c_U3f_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)((),  #125 (line in Coconut source)
        try_(string(style.commentEnd)))), ((_coconut_op_U2a_U3e)(_coconut_where_part_0, lazy(lambda: _coconut_where_inside_0)))),  #126 (line in Coconut source)
        "end of comment"))  #127 (line in Coconut source)


    # Characters and strings:


    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(try_(string(style.commentStart)), _coconut_where_inside_0)  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment)  #117 (line in Coconut source)


_ESCAPES = dict(zip("abfnrtv\\\"'", "\a\b\f\n\r\t\v\\\"'"))  #134 (line in Coconut source)

_ASCII = {  #136 (line in Coconut source)
    **dict(zip(  #137 (line in Coconut source)
        "NUL SOH STX ETX EOT ENQ ACK BEL DLE DC1 DC2 DC3 DC4 NAK SYN ETB CAN SUB ESC DEL"  #138 (line in Coconut source)
        .split(),  #139 (line in Coconut source)
        "\x00\x01\x02\x03\x04\x05\x06\x07\x10\x11\x12\x13\x14\x15\x16\x17\x18\x1a\x1b\x7f")),  #140 (line in Coconut source)
    **dict(zip(  #142 (line in Coconut source)
        "BS HT LF VT FF CR SO SI EM FS GS RS US SP".split(),  #143 (line in Coconut source)
        "\x08\x09\x0a\x0b\x0c\x0d\x0e\x0f\x19\x1c\x1d\x1e\x1f "))}  #144 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _numeral(base: int, baseDigit: Parser[str]) -> Parser[int]:  #149 (line in Coconut source)
    return _coconut_tail_call_of(_some(baseDigit).__fmap__)(lambda digits: int("".join(digits), base))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numeral)  #149 (line in Coconut source)


decimal: Parser[int] = _numeral(10, digit)  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
hexadecimal: Parser[int] = (_coconut_op_U2a_U3e)(oneOf("xX"), _numeral(16, hexDigit))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
octal: Parser[int] = (_coconut_op_U2a_U3e)(oneOf("oO"), _numeral(8, octDigit))  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)

_escapedNumber = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #157 (line in Coconut source)
    decimal, ((_coconut_op_U2a_U3e)(  #158 (line in Coconut source)
    char("o"), _numeral(8, octDigit)))), ((_coconut_op_U2a_U3e)(  #159 (line in Coconut source)
    char("x"), _numeral(16, hexDigit))))  #160 (line in Coconut source)
    ).__bind__(  #161 (line in Coconut source)
    lambda n: pure(chr(n)) if n <= 0x10ffff  #162 (line in Coconut source)
    else unexpected("out-of-range numeric escape sequence"))  #163 (line in Coconut source)

_escapeCode: Parser[str] = ((_coconut_op_U3c_U3f_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #166 (line in Coconut source)
    oneOf(_ESCAPES).__fmap__(_ESCAPES.__getitem__),  #167 (line in Coconut source)
    _escapedNumber),  #168 (line in Coconut source)
    choice([try_(string(name)).__fmap__(const(c)) for name, c in _ASCII.items()])), ((_coconut_op_U2a_U3e)(  #169 (line in Coconut source)
    char("^"), ((_coconut_op_U3c_U7c_U3e)(upper, char("@"))))).__fmap__(lambda c: chr(ord(c) - ord("@")))),  #170 (line in Coconut source)
    "escape code"))  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _letter_of(quote: str) -> Parser[str]:  #175 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(lambda c: c != quote and c != "\\" and c > "\x1a")  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_letter_of)  #175 (line in Coconut source)


characterChar: Parser[str] = ((_coconut_op_U3c_U3f_U3e)((_coconut_op_U3c_U7c_U3e)(  #179 (line in Coconut source)
    _letter_of("'"), ((_coconut_op_U2a_U3e)(char("\\"), _escapeCode))), "literal character"))  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)
charLiteral: Parser[str] = token((_coconut_op_U3c_U3f_U3e)(  #182 (line in Coconut source)
    between(char("'"), (_coconut_op_U3c_U3f_U3e)(char("'"), "end of character"), characterChar), "character"))  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _stringLiteral(quote: str) -> Parser[str]:  #187 (line in Coconut source)
    _coconut_where_gap_0 = (_coconut_op_U2a_U3e)(skipSome(space), ((_coconut_op_U3c_U3f_U3e)(char("\\"), "end of string gap")))  #193 (line in Coconut source)
    _coconut_where_escape_0 = (_coconut_op_U2a_U3e)(char("\\"), ((_coconut_op_U3c_U7c_U3e)((((_coconut_op_U3c_U7c_U3e)(  #194 (line in Coconut source)
        _coconut_where_gap_0, char("&"))).__fmap__(const(""))), _escapeCode)))  #195 (line in Coconut source)
    _coconut_where_piece_0 = (_coconut_op_U3c_U3f_U3e)((_coconut_op_U3c_U7c_U3e)(_letter_of(quote), _coconut_where_escape_0), "string character")  #197 (line in Coconut source)


    return _coconut_tail_call_of(token)((_coconut_op_U3c_U3f_U3e)(  #188 (line in Coconut source)
        between(  #189 (line in Coconut source)
            char(quote), (_coconut_op_U3c_U3f_U3e)(char(quote), "end of string"), _many(_coconut_where_piece_0)  #190 (line in Coconut source)
        ).__fmap__("".join), "string"))  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stringLiteral)  #187 (line in Coconut source)


stringLiteral: Parser[str] = _stringLiteral('"')  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)
stringLiteral_: Parser[str] = _stringLiteral("'")  # stringLiteral'  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # stringLiteral'  #201 (line in Coconut source)


# Numbers:


_sign: Parser[T.Any] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #207 (line in Coconut source)
    char("-").__fmap__(const((_coconut_minus))), char("+").__fmap__(const(ident))), pure(ident)))  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)
_zeroNumber: Parser[int] = ((_coconut_op_U3c_U3f_U3e)((_coconut_op_U2a_U3e)(  #210 (line in Coconut source)
    char("0"), ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(hexadecimal, octal), decimal), pure(0)))), ""))  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)
_natural: Parser[int] = (_coconut_op_U3c_U3f_U3e)((_coconut_op_U3c_U7c_U3e)(_zeroNumber, decimal), "natural")  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
natural: Parser[int] = token(_natural)  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)
integer_: Parser[int] = ((_coconut_op_U3c_U3f_U3e)(  # integer'  #215 (line in Coconut source)
    _sign.__bind__(lambda f: ((_coconut_op_U3c_U7c_U3e)(_zeroNumber, decimal)).__fmap__(f)), "integer"))  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # integer'  #215 (line in Coconut source)
integer: Parser[int] = ((_coconut_op_U3c_U3f_U3e)(  #218 (line in Coconut source)
    token(token(_sign.__bind__(lambda f: _natural.__fmap__(f)))), "integer"))  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)

_fraction: Parser[Scientific] = (_coconut_op_U2a_U3e)(char("."), ((_coconut_op_U3c_U3f_U3e)(_some(digit), "fraction")).__fmap__(  #222 (line in Coconut source)
    lambda digits: _scientific(int("".join(digits)), -len(digits))))  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)
_exponent: Parser[Scientific] = ((_coconut_op_U3c_U3f_U3e)((_coconut_op_U2a_U3e)(  #225 (line in Coconut source)
    oneOf("eE"), _sign.__bind__(lambda f: ((_coconut_op_U3c_U3f_U3e)(decimal, "exponent")).__fmap__(f)).__fmap__(  #226 (line in Coconut source)
        lambda n: _scientific(1, n))),  #227 (line in Coconut source)
    "exponent"))  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #225 (line in Coconut source)
def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #230 (line in Coconut source)
    if TYPE_CHECKING:  #230 (line in Coconut source)
        part = power = _coconut.typing.cast(_coconut.typing.Any, None)  #230 (line in Coconut source)
    else:  #233 (line in Coconut source)
        try: part = _coconut_lambda_locals_0['part'] if 'part' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #233 (line in Coconut source)
        except _coconut.NameError: pass  #233 (line in Coconut source)
        try: power = _coconut_lambda_locals_0['power'] if 'power' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #233 (line in Coconut source)
        except _coconut.NameError: pass  #233 (line in Coconut source)
    def _coconut_lambda_0(n: int):  #233 (line in Coconut source)
        return (n + part) * power  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #230 (line in Coconut source)




    return _coconut_lambda_0  #230 (line in Coconut source)

def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #230 (line in Coconut source)
    if TYPE_CHECKING:  #230 (line in Coconut source)
        power = _coconut.typing.cast(_coconut.typing.Any, None)  #230 (line in Coconut source)
    else:  #236 (line in Coconut source)
        try: power = _coconut_lambda_locals_1['power'] if 'power' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #236 (line in Coconut source)
        except _coconut.NameError: pass  #236 (line in Coconut source)
    def _coconut_lambda_1(n: int):  #236 (line in Coconut source)
        return n * power  #236 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1)  #230 (line in Coconut source)




    return _coconut_lambda_1  #230 (line in Coconut source)

_fractionAndExponent: Parser[T.Any] = ((_coconut_op_U3c_U7c_U3e)(  #230 (line in Coconut source)
    _fraction.__bind__(  #231 (line in Coconut source)
        lambda part: option(_scientific(1, 0), _exponent).__fmap__(  #232 (line in Coconut source)
            lambda power: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: part, lambda: power, )))))),  #233 (line in Coconut source)
    _exponent.__fmap__(lambda power: (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: power, )))))))  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
_floating: Parser[Scientific] = decimal.__bind__(  #238 (line in Coconut source)
    lambda n: _fractionAndExponent.__fmap__(lambda f: f(n)))  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)
_rest_of_number: Parser[T.Any] = try_(_fractionAndExponent).__fmap__(lambda f: _coconut_base_compose(f, (Right, 0, False)))  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)
_decimalFloat: Parser[Either[int, Scientific]] = decimal.__bind__(  #242 (line in Coconut source)
    lambda n: option(Left, _rest_of_number).__fmap__(lambda f: f(n)))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)
_naturalFloating: Parser[Either[int, Scientific]] = (  #245 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(char("0"), ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U7c_U3e)(  #246 (line in Coconut source)
        hexadecimal, octal)).__fmap__(Left),  #247 (line in Coconut source)
        _decimalFloat),  #248 (line in Coconut source)
        _rest_of_number.__fmap__(lambda f: f(0))),  #249 (line in Coconut source)
        pure(Left(0)))))),  #250 (line in Coconut source)
    _decimalFloat))  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)

scientific: Parser[Scientific] = token((_coconut_op_U3c_U3f_U3e)(_floating, "scientific"))  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)
double: Parser[float] = token((_coconut_op_U3c_U3f_U3e)(_floating.__fmap__(toRealFloat), "double"))  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)
naturalOrScientific: Parser[Either[int, Scientific]] = token((_coconut_op_U3c_U3f_U3e)(  #257 (line in Coconut source)
    _naturalFloating, "number"))  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)
integerOrScientific: Parser[Either[int, Scientific]] = token((_coconut_op_U3c_U3f_U3e)(  #260 (line in Coconut source)
    optional(oneOf("+-")).__bind__(  #261 (line in Coconut source)
        lambda sign: _naturalFloating.__fmap__(  #262 (line in Coconut source)
            _coconut_partial(either, _coconut_base_compose((_coconut_minus), (Left, 0, False)), _coconut_base_compose((_coconut_minus), (Right, 0, False))) if sign == Just("-") else ident)),  #263 (line in Coconut source)
    "number"))  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _with_float(number: Either[int, Scientific]) -> Either[int, float]:  #269 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #269 (line in Coconut source)
            if _coconut.isinstance(number, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(number, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #269 (line in Coconut source)
                pass  #269 (line in Coconut source)
            else:  #269 (line in Coconut source)
                _coconut.match_must_be_total(number)  #269 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        if _coconut.isinstance(number, Left):  #271 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Left)(number))[0]  #271 (line in Coconut source)
            return Left(n)  #271 (line in Coconut source)
        if _coconut.isinstance(number, Right):  #272 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(number))[0]  #272 (line in Coconut source)
            return Right(toRealFloat(x))  #272 (line in Coconut source)


        raise _coconut.NotImplementedError  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('1 number', {"number": 'Either[int, Scientific]', "return": 'Either[int, float]'})  #269 (line in Coconut source)
    def _with_float(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #271 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_0 = True  #271 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #271 (line in Coconut source)
                        _coconut_match_check_0 = None  #271 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                n = _coconut_match_set_name_n  #271 (line in Coconut source)

                return _coconut_tail_call_of(Left)(n)  #271 (line in Coconut source)

        if not _coconut_match_check_0:  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #272 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_0 = True  #272 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #272 (line in Coconut source)
                        _coconut_match_check_0 = None  #272 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)
                x = _coconut_match_set_name_x  #272 (line in Coconut source)

                return _coconut_tail_call_of(Right)(toRealFloat(x))  #272 (line in Coconut source)



        if not _coconut_match_check_0:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_float', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #269 (line in Coconut source)




naturalOrDouble: Parser[Either[int, float]] = naturalOrScientific.__fmap__(_with_float)  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)
integerOrDouble: Parser[Either[int, float]] = integerOrScientific.__fmap__(_with_float)  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)


# Symbols:


@_coconut_tco  #282 (line in Coconut source)
def symbol(name: str) -> Parser[str]:  #282 (line in Coconut source)
    """
    symbol :: TokenParsing m => String -> m String
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(token)(string(name))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol)  #282 (line in Coconut source)


textSymbol = symbol  #289 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def symbolic(c: str) -> Parser[str]:  #292 (line in Coconut source)
    """
    symbolic :: TokenParsing m => Char -> m Char
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(token)(char(c))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbolic)  #292 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def parens(p: Parser[_coconut_typevar_A_4]) -> Parser[_coconut_typevar_A_4]:  #299 (line in Coconut source)
    """
    parens :: TokenParsing m => m a -> m a
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(between)(symbolic("("), symbolic(")"), p)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #299 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def braces(p: Parser[_coconut_typevar_A_5]) -> Parser[_coconut_typevar_A_5]:  #306 (line in Coconut source)
    """
    braces :: TokenParsing m => m a -> m a
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(between)(symbolic("{"), symbolic("}"), p)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #306 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def angles(p: Parser[_coconut_typevar_A_6]) -> Parser[_coconut_typevar_A_6]:  #313 (line in Coconut source)
    """
    angles :: TokenParsing m => m a -> m a
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(between)(symbolic("<"), symbolic(">"), p)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles)  #313 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def brackets(p: Parser[_coconut_typevar_A_7]) -> Parser[_coconut_typevar_A_7]:  #320 (line in Coconut source)
    """
    brackets :: TokenParsing m => m a -> m a
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(between)(symbolic("["), symbolic("]"), p)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #320 (line in Coconut source)


semi: Parser[str] = token((_coconut_op_U3c_U3f_U3e)(satisfy((_coconut_complex_partial(_coconut.operator.eq, {1: ";"}, 2, ()))), ";"))  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)
comma: Parser[str] = symbolic(",")  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)
colon: Parser[str] = symbolic(":")  #329 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #329 (line in Coconut source)
dot: Parser[str] = symbolic(".")  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def semiSep(p: Parser[_coconut_typevar_A_8]) -> Parser[T.List[_coconut_typevar_A_8]]:  #333 (line in Coconut source)
    """
    semiSep :: TokenParsing m => m a -> m [a]
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(sepBy)(p, semi)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiSep)  #333 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def semiSep1(p: Parser[_coconut_typevar_A_9]) -> Parser[T.List[_coconut_typevar_A_9]]:  #340 (line in Coconut source)
    """
    semiSep1 :: TokenParsing m => m a -> m [a]
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1)(p, semi)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiSep1)  #340 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def commaSep(p: Parser[_coconut_typevar_A_10]) -> Parser[T.List[_coconut_typevar_A_10]]:  #347 (line in Coconut source)
    """
    commaSep :: TokenParsing m => m a -> m [a]
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(sepBy)(p, comma)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaSep)  #347 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def commaSep1(p: Parser[_coconut_typevar_A_11]) -> Parser[T.List[_coconut_typevar_A_11]]:  #354 (line in Coconut source)
    """
    commaSep1 :: TokenParsing m => m a -> m [a]
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1)(p, comma)  #358 (line in Coconut source)


# Names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaSep1)  #354 (line in Coconut source)


class IdentifierStyle(_coconut.NamedTuple("IdentifierStyle", [("styleName", 'str'), ("styleStart", 'Parser[str]'), ("styleLetter", 'Parser[str]'), ("styleReserved", 'T.FrozenSet[str]')])):  #364 (line in Coconut source)
    """
    data IdentifierStyle m = IdentifierStyle
      { _styleName     :: String
      , _styleStart    :: m Char
      , _styleLetter   :: m Char
      , _styleReserved :: HashSet String
      }
    -- a kind of name, and which of them names of its kind can't be
    """  #378 (line in Coconut source)


    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('styleName', 'styleStart', 'styleLetter', 'styleReserved')  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        styleName: str  #364 (line in Coconut source)
        styleStart: Parser[str]  #364 (line in Coconut source)
        styleLetter: Parser[str]  #364 (line in Coconut source)
        styleReserved: T.FrozenSet[str]  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (styleName, styleStart, styleLetter, styleReserved,) = _coconut.data_field_getters(4)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)
    def __new__(cls,  #364 (line in Coconut source)
        styleName: str,  #365 (line in Coconut source)
        styleStart: Parser[str],  #366 (line in Coconut source)
        styleLetter: Parser[str],  #367 (line in Coconut source)
        styleReserved: T.FrozenSet[str]=_coconut.frozenset()):  #368 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (styleName, styleStart, styleLetter, styleReserved))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #364 (line in Coconut source)
        _field_defaults = {"styleReserved": __new__.__defaults__[0]}  #364 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('styleName', 'styleStart', 'styleLetter', 'styleReserved'))  #364 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def reserve(style: IdentifierStyle, name: str) -> Parser[Unit]:  #381 (line in Coconut source)
    """
    reserve :: (TokenParsing m, Monad m) => IdentifierStyle m -> String -> m ()
    -- a reserved name, which doesn't go on
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(token)(try_((_coconut_op_U2a_U3e)(  #386 (line in Coconut source)
        string(name), ((_coconut_op_U3c_U3f_U3e)(notFollowedBy(style.styleLetter), "end of " + show(name))))))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reserve)  #381 (line in Coconut source)


reserveText = reserve  #391 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def identifier(style: IdentifierStyle) -> Parser[str]:  #394 (line in Coconut source)
    """
    ident :: (TokenParsing m, Monad m, IsString s) => IdentifierStyle m -> m s
    """  #397 (line in Coconut source)
    _coconut_where_name_0 = (_coconut_op_U3c_U3f_U3e)(style.styleStart.__bind__(  #402 (line in Coconut source)
        lambda c: _many(style.styleLetter).__fmap__(lambda cs: c + "".join(cs))),  #403 (line in Coconut source)
        style.styleName)  #404 (line in Coconut source)


    return _coconut_tail_call_of(token)(try_(_coconut_where_name_0.__bind__(  #398 (line in Coconut source)
        lambda s: unexpected(f"reserved {style.styleName} {show(s)}")  #399 (line in Coconut source)
        if s in style.styleReserved else pure(s))))  #400 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(identifier)  #394 (line in Coconut source)


_operatorLetter = oneOf(":!#$%&*+./<=>?@\\^|-~")  #407 (line in Coconut source)
emptyOps = IdentifierStyle("operator", _operatorLetter, _operatorLetter)  #408 (line in Coconut source)
haskell98Ops = emptyOps._replace(  #409 (line in Coconut source)
    styleReserved=frozenset(":: .. = \\ | <- -> @ ~ =>".split()))  #410 (line in Coconut source)
haskellOps = haskell98Ops  #412 (line in Coconut source)

emptyIdents = IdentifierStyle(  #414 (line in Coconut source)
    "identifier", (_coconut_op_U3c_U7c_U3e)(letter, char("_")), (_coconut_op_U3c_U7c_U3e)(alphaNum, oneOf("_'")))  #415 (line in Coconut source)
haskell98Idents = emptyIdents._replace(styleReserved=frozenset((  #417 (line in Coconut source)
        "let in case of if then else data type class default deriving do import infix "  #419 (line in Coconut source)
        + "infixl infixr instance module newtype where primitive"  #420 (line in Coconut source)
    ).split()))  #421 (line in Coconut source)
haskellIdents = haskell98Idents._replace(  #423 (line in Coconut source)
    styleLetter=(_coconut_op_U3c_U7c_U3e)(haskell98Idents.styleLetter, char("#")),  #424 (line in Coconut source)
    styleReserved=haskell98Idents.styleReserved | frozenset(  #425 (line in Coconut source)
        "foreign import export primitive _ccall_ _casm_ forall".split()))  #426 (line in Coconut source)


__all__ = [  #431 (line in Coconut source)
    "angles",  #432 (line in Coconut source)
    "braces",  #433 (line in Coconut source)
    "brackets",  #434 (line in Coconut source)
    "buildSomeSpaceParser",  #435 (line in Coconut source)
    "characterChar",  #436 (line in Coconut source)
    "charLiteral",  #437 (line in Coconut source)
    "colon",  #438 (line in Coconut source)
    "comma",  #439 (line in Coconut source)
    "commaSep",  #440 (line in Coconut source)
    "commaSep1",  #441 (line in Coconut source)
    "CommentStyle",  #442 (line in Coconut source)
    "decimal",  #443 (line in Coconut source)
    "dot",  #444 (line in Coconut source)
    "double",  #445 (line in Coconut source)
    "emptyCommentStyle",  #446 (line in Coconut source)
    "emptyIdents",  #447 (line in Coconut source)
    "emptyOps",  #448 (line in Coconut source)
    "haskell98Idents",  #449 (line in Coconut source)
    "haskell98Ops",  #450 (line in Coconut source)
    "haskellCommentStyle",  #451 (line in Coconut source)
    "haskellIdents",  #452 (line in Coconut source)
    "haskellOps",  #453 (line in Coconut source)
    "hexadecimal",  #454 (line in Coconut source)
    "identifier",  #455 (line in Coconut source)
    "IdentifierStyle",  #456 (line in Coconut source)
    "integer",  #457 (line in Coconut source)
    "integer_",  #458 (line in Coconut source)
    "integerOrDouble",  #459 (line in Coconut source)
    "integerOrScientific",  #460 (line in Coconut source)
    "javaCommentStyle",  #461 (line in Coconut source)
    "natural",  #462 (line in Coconut source)
    "naturalOrDouble",  #463 (line in Coconut source)
    "naturalOrScientific",  #464 (line in Coconut source)
    "octal",  #465 (line in Coconut source)
    "parens",  #466 (line in Coconut source)
    "reserve",  #467 (line in Coconut source)
    "reserveText",  #468 (line in Coconut source)
    "scalaCommentStyle",  #469 (line in Coconut source)
    "scientific",  #470 (line in Coconut source)
    "semi",  #471 (line in Coconut source)
    "semiSep",  #472 (line in Coconut source)
    "semiSep1",  #473 (line in Coconut source)
    "someSpace",  #474 (line in Coconut source)
    "stringLiteral",  #475 (line in Coconut source)
    "stringLiteral_",  #476 (line in Coconut source)
    "symbol",  #477 (line in Coconut source)
    "symbolic",  #478 (line in Coconut source)
    "textSymbol",  #479 (line in Coconut source)
    "token",  #480 (line in Coconut source)
    "unlined",  #481 (line in Coconut source)
    "unspaced",  #482 (line in Coconut source)
    "whiteSpace",  #483 (line in Coconut source)
    "withSomeSpace"]  #484 (line in Coconut source)
