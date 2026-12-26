#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7f50a25

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Attoparsec/Text/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Attoparsec.Text (the attoparsec package): fast parsers of text that might
arrive in pieces.

    from prelude.Data.Attoparsec.Text import *

    @do
    async def setting() -> Parser[(str; int)]:
        name = await takeWhile1(isAlpha)
        await skipSpace
        await char("=")
        await skipSpace
        return decimal.__fmap__(n => (name, n))

    parseOnly(setting(), "width = 80") == Right(("width", 80))

parse runs a parser on input that isn't all there yet. If the parser needs
more, the result is a Partial, and feed gives it the next piece, or an empty
str at the end:

    result = parse(setting(), "wid")
    feed(feed(feed(result, "th=8"), "0"), "") == Done("", ("width", 80))

A parser that ends with something that might go on, as a number does, needs to
be told that the input ended; parseOnly does that.

Parsers always go back to where they started when they fail, so there's no
try, and the error messages are short; for messages that are meant for people,
use Text.Megaparsec.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #32 (line in Coconut source)
    import typing as T  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    try:  #32 (line in Coconut source)
        T = _coconut.typing  #32 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #32 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #32 (line in Coconut source)
from fractions import Fraction as _Fraction  #33 (line in Coconut source)

from prelude.base.classes import seqAl  #35 (line in Coconut source)
from prelude.base.classes import seqAr  #35 (line in Coconut source)
from prelude.base.foldable import mapM_  #36 (line in Coconut source)
from prelude.base.show import showLitChar  #37 (line in Coconut source)
from prelude.base.types import Maybe  #38 (line in Coconut source)
from prelude.base.types import Left  #38 (line in Coconut source)
from prelude.base.types import Right  #38 (line in Coconut source)
from prelude.base.types import Unit  #38 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Attoparsec.Combinator")  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Data.Attoparsec.Combinator import *  # NOQA (re-exported)  #39 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Data.Attoparsec.Combinator import _coconut_op_U3c_U3f_U3e  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Parser  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import IResult  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Fail  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Partial  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Done  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import asParser  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import compareResults  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import eitherResult  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import match_  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import maybeResult  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parse  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseOnly  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseTest  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseWith  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import string  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _class_members  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _element  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _int_or_float  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _number_parser  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _peek  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _peek_now  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _reader  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _rest  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _scanner  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _signed  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _take_while  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _take_while1  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _unsigned_str  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import take  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Char import isAlpha  #72 (line in Coconut source)
from prelude.Data.Char import isDigit  #72 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #72 (line in Coconut source)
from prelude.Data.Char import isSpace  #72 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #73 (line in Coconut source)
from prelude.Data.Scientific import toRealFloat  #73 (line in Coconut source)


Result = IResult  #78 (line in Coconut source)


# Characters:


@_coconut_tco  #84 (line in Coconut source)
def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parser[str]:  #84 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parser Char
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_element)(pred, "satisfy")  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #84 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def satisfyWith(func: _coconut.typing.Callable[[str], _coconut_typevar_A_0], pred: _coconut.typing.Callable[[_coconut_typevar_A_0], bool]) -> Parser[_coconut_typevar_A_0]:  #91 (line in Coconut source)
    """
    satisfyWith :: (Char -> a) -> (a -> Bool) -> Parser a
    -- the next character, converted with func, if pred holds for that
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_element)(pred, "satisfyWith", func)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfyWith)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def skip(pred: _coconut.typing.Callable[[str], bool]) -> Parser[Unit]:  #99 (line in Coconut source)
    """
    skip :: (Char -> Bool) -> Parser ()
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_element(pred, "skip").__fmap__)(const(()))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def char(c: str) -> Parser[str]:  #106 (line in Coconut source)
    """
    char :: Char -> Parser Char
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy((_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ()))), showLitChar(c))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def notChar(c: str) -> Parser[str]:  #113 (line in Coconut source)
    """
    notChar :: Char -> Parser Char
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy((_coconut_complex_partial(_coconut.operator.ne, {1: c}, 2, ()))), "not " + showLitChar(c))  #117 (line in Coconut source)


#: anyChar :: Parser Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(notChar)  #113 (line in Coconut source)


anyChar: Parser[str] = satisfy(const(True))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
#: digit :: Parser Char
#: -- one of 0 to 9
digit: Parser[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
#: letter :: Parser Char
letter: Parser[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)
#: space :: Parser Char
space: Parser[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)

#: peekChar :: Parser (Maybe Char)
#: -- the next character, or Nothing at the end, without reading it
peekChar: Parser[Maybe[str]] = _reader(_coconut_partial(_peek, ident))  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)

#: peekChar' :: Parser Char
#: -- the next character, without reading it; fails at the end
peekChar_: Parser[str] = _reader(_coconut_partial(_peek_now, ident))  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


def inClass(spec: str) -> _coconut.typing.Callable[[str], bool]:  #139 (line in Coconut source)
    """
    inClass :: String -> Char -> Bool
    -- whether a character is one of those in spec, which can have ranges:
    --  inClass("a-zA-Z_"). (To include a -, put it first or last.)
    """  #144 (line in Coconut source)
    members = _class_members(spec)  #145 (line in Coconut source)
    return lambda c: c in members  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inClass)  #139 (line in Coconut source)


def notInClass(spec: str) -> _coconut.typing.Callable[[str], bool]:  #149 (line in Coconut source)
    """
    notInClass :: String -> Char -> Bool
    """  #152 (line in Coconut source)
    members = _class_members(spec)  #153 (line in Coconut source)
    return lambda c: c not in members  #154 (line in Coconut source)


# Strings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notInClass)  #149 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def stringCI(s: str) -> Parser[str]:  #160 (line in Coconut source)
    """
    stringCI :: Text -> Parser Text
    -- s, regardless of case; gives the text as it was in the input. (asciiCI
    --  is faster, if s is only ASCII.)
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_folded, s.casefold(), 0))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringCI)  #160 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _folded(target: str, size: int, buf: str, start: int, done: bool) -> T.Any:  #169 (line in Coconut source)
    # (folding can change how many characters there are)
    while True:  #169 (line in Coconut source)
        if size > len(target):  #171 (line in Coconut source)
            return _coconut_tail_call_of(Left)("Failed reading: stringCI")  #172 (line in Coconut source)
        if start + size > len(buf):  #173 (line in Coconut source)
            return _coconut_partial(_folded, target, size)  #174 (line in Coconut source)
        if buf[start:start + size].casefold() == target:  #175 (line in Coconut source)
            return _coconut_tail_call_of(Right)((buf[start:start + size], start + size))  #176 (line in Coconut source)
        try:  #177 (line in Coconut source)
            _coconut_tre_check_0 = _folded is _coconut_recursive_func_0  #177 (line in Coconut source)
        except _coconut.NameError:  #177 (line in Coconut source)
            _coconut_tre_check_0 = False  #177 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #177 (line in Coconut source)
            (target, size, buf, start, done,) = (target, size + 1, buf, start, done,)  #177 (line in Coconut source)
            continue  #177 (line in Coconut source)
        else:  #177 (line in Coconut source)
            return _coconut_tail_call_of(_folded)(target, size + 1, buf, start, done)  #177 (line in Coconut source)
        return None  #169 (line in Coconut source)


_coconut_recursive_func_0 = _folded  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded)  #169 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def asciiCI(s: str) -> Parser[str]:  #180 (line in Coconut source)
    """
    asciiCI :: Text -> Parser Text
    -- s, regardless of the case of any ASCII letters; gives the text as it
    --  was in the input
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(match_(asParser(mapM_(_ascii_char_ci, s))).__fmap__)(_coconut.operator.itemgetter((0)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiCI)  #180 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _ascii_char_ci(c: str) -> Parser[str]:  #189 (line in Coconut source)
    if c.isascii() and c.isalpha():  #190 (line in Coconut source)
        return _coconut_tail_call_of(char(c).__alt__)(char(c.swapcase()))  #190 (line in Coconut source)
    return _coconut_tail_call_of(char)(c)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ascii_char_ci)  #189 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[str], bool]) -> Parser[str]:  #193 (line in Coconut source)
    """
    takeWhile :: (Char -> Bool) -> Parser Text
    -- the longest run of characters that pred holds for, which can be empty
    --  (so many(takeWhile(...)) never ends)
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_take_while)(pred)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #193 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def takeWhile1(pred: _coconut.typing.Callable[[str], bool]) -> Parser[str]:  #202 (line in Coconut source)
    """
    takeWhile1 :: (Char -> Bool) -> Parser Text
    -- takeWhile, but fails if there isn't at least one
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_take_while1)(pred)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1)  #202 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def takeTill(pred: _coconut.typing.Callable[[str], bool]) -> Parser[str]:  #210 (line in Coconut source)
    """
    takeTill :: (Char -> Bool) -> Parser Text
    -- everything before the first character that pred holds for
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(_take_while)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTill)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def skipWhile(pred: _coconut.typing.Callable[[str], bool]) -> Parser[Unit]:  #218 (line in Coconut source)
    """
    skipWhile :: (Char -> Bool) -> Parser ()
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(_take_while(pred).__fmap__)(const(()))  #222 (line in Coconut source)


#: skipSpace :: Parser ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipWhile)  #218 (line in Coconut source)


skipSpace: Parser[Unit] = skipWhile(isSpace)  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def scan(state: _coconut_typevar_S_0, func: _coconut.typing.Callable[[_coconut_typevar_S_0, str], Maybe[_coconut_typevar_S_0]]) -> Parser[str]:  #229 (line in Coconut source)
    """
    scan :: s -> (s -> Char -> Maybe s) -> Parser Text
    -- characters for as long as func gives a new state for them
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(_scanner(state, func).__fmap__)(_coconut.operator.itemgetter((0)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #229 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def runScanner(state: _coconut_typevar_S_1, func: _coconut.typing.Callable[[_coconut_typevar_S_1, str], Maybe[_coconut_typevar_S_1]]) -> Parser[(_coconut.typing.Tuple[str, _coconut_typevar_S_1])]:  #237 (line in Coconut source)
    """
    runScanner :: s -> (s -> Char -> Maybe s) -> Parser (Text, s)
    -- scan, with the last state
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_scanner)(state, func)  #242 (line in Coconut source)


#: takeText :: Parser Text
#: -- all of the rest of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runScanner)  #237 (line in Coconut source)


takeText: Parser[str] = _reader(_rest)  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)
takeLazyText = takeText  #248 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _coconut_op_U2e_U2a_U3e(s: str, p: Parser[T.Any]) -> Parser[T.Any]:  #251 (line in Coconut source)
    """
    (.*>) :: Text -> Parser a -> Parser a
    -- p after s
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(asParser)((seqAr)(string(s), p))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2a_U3e)  #251 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _coconut_op_U3c_U2a_U2e(p: Parser[T.Any], s: str) -> Parser[T.Any]:  #259 (line in Coconut source)
    """
    (<*.) :: Parser a -> Text -> Parser a
    -- p before s
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(asParser)((seqAl)(p, string(s)))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U2e)  #259 (line in Coconut source)


def isEndOfLine(c: str) -> bool:  #267 (line in Coconut source)
    """
    isEndOfLine :: Char -> Bool
    """  #270 (line in Coconut source)
    return c in ("\n", "\r")  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEndOfLine)  #267 (line in Coconut source)


def isHorizontalSpace(c: str) -> bool:  #274 (line in Coconut source)
    """
    isHorizontalSpace :: Char -> Bool
    """  #277 (line in Coconut source)
    return c in (" ", "\t")  #278 (line in Coconut source)


#: endOfLine :: Parser ()
#: -- "\n" or "\r\n"
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isHorizontalSpace)  #274 (line in Coconut source)


endOfLine: Parser[Unit] = char("\n").__alt__(string("\r\n")).__fmap__(const(()))  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)


# Numbers:


#: data Number = I Integer | D Double
if TYPE_CHECKING:  #290 (line in Coconut source)
    Number = _coconut.TypeAliasType("Number", '_coconut.typing.Union[int, float]')  # type: _coconut.typing.TypeAlias  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    Number = _coconut_type_alias('Number', '_coconut.typing.Union[int, float]', _coconut.globals())  #290 (line in Coconut source)



#: decimal :: Integral a => Parser a
#: -- an integer without a sign
decimal: Parser[int] = takeWhile1(isDigit).__fmap__(int)  #295 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)

#: hexadecimal :: (Integral a, Bits a) => Parser a
#: -- a hexadecimal integer, without a 0x
hexadecimal: Parser[int] = takeWhile1(isHexDigit).__fmap__(_coconut_complex_partial(int, {1: 16}, 2, ()))  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def signed(p: Parser[_coconut_typevar_N_0]) -> Parser[_coconut_typevar_N_0]:  #302 (line in Coconut source)
    """
    signed :: Num a => Parser a -> Parser a
    -- a number that might have a sign before it
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_signed)(char("-"), char("+"), p)  #307 (line in Coconut source)


#: scientific :: Parser Scientific
#: -- a number that might have a sign, a decimal point, and an exponent
if not TYPE_CHECKING: _coconut_lazy_annotate_def(signed)  #302 (line in Coconut source)


scientific: Parser[Scientific] = _number_parser(_unsigned_str, ident)  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #312 (line in Coconut source)

#: double :: Parser Double
#: -- the float nearest to scientific's result (there's no syntax for NaN or
#: --  infinity)
double: Parser[float] = scientific.__fmap__(toRealFloat)  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)

#: rational :: Fractional a => Parser a
#: -- scientific's result as a Rational. Don't use it on input from someone
#: --  else: 1e1000000000 takes up a lot of memory.
rational: Parser[_Fraction] = scientific.__fmap__(_Fraction)  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)

#: number :: Parser Number
#: -- an int, or a float if it has digits after the decimal point; what
#: --  rational says about large exponents is true of this one as well
number: Parser[Number] = scientific.__fmap__(_int_or_float)  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U3f_U3e",  #330 (line in Coconut source)
    "IResult",  #332 (line in Coconut source)
    "Fail",  #333 (line in Coconut source)
    "Partial",  #334 (line in Coconut source)
    "Done",  #335 (line in Coconut source)
    "compareResults",  #336 (line in Coconut source)
    "eitherResult",  #337 (line in Coconut source)
    "match_",  #338 (line in Coconut source)
    "lazy",  #339 (line in Coconut source)
    "maybeResult",  #340 (line in Coconut source)
    "parse",  #341 (line in Coconut source)
    "parseOnly",  #342 (line in Coconut source)
    "parseTest",  #343 (line in Coconut source)
    "parseWith",  #344 (line in Coconut source)
    "string",  #345 (line in Coconut source)
    "take",  #346 (line in Coconut source)
    "Parser",  #347 (line in Coconut source)
    "atEnd",  #348 (line in Coconut source)
    "endOfInput",  #349 (line in Coconut source)
    "feed",  #350 (line in Coconut source)
    "try_",  #351 (line in Coconut source)
    "choice",  #352 (line in Coconut source)
    "option",  #353 (line in Coconut source)
    "many_",  #354 (line in Coconut source)
    "many1",  #355 (line in Coconut source)
    "many1_",  #356 (line in Coconut source)
    "count",  #357 (line in Coconut source)
    "manyTill",  #358 (line in Coconut source)
    "manyTill_",  #359 (line in Coconut source)
    "sepBy",  #360 (line in Coconut source)
    "sepBy_",  #361 (line in Coconut source)
    "sepBy1",  #362 (line in Coconut source)
    "sepBy1_",  #363 (line in Coconut source)
    "skipMany",  #364 (line in Coconut source)
    "skipMany1",  #365 (line in Coconut source)
    "eitherP",  #366 (line in Coconut source)
    "Result",  #367 (line in Coconut source)
    "satisfy",  #368 (line in Coconut source)
    "satisfyWith",  #369 (line in Coconut source)
    "skip",  #370 (line in Coconut source)
    "char",  #371 (line in Coconut source)
    "notChar",  #372 (line in Coconut source)
    "anyChar",  #373 (line in Coconut source)
    "digit",  #374 (line in Coconut source)
    "letter",  #375 (line in Coconut source)
    "space",  #376 (line in Coconut source)
    "peekChar",  #377 (line in Coconut source)
    "peekChar_",  #378 (line in Coconut source)
    "inClass",  #379 (line in Coconut source)
    "notInClass",  #380 (line in Coconut source)
    "stringCI",  #381 (line in Coconut source)
    "asciiCI",  #382 (line in Coconut source)
    "takeWhile",  #383 (line in Coconut source)
    "takeWhile1",  #384 (line in Coconut source)
    "takeTill",  #385 (line in Coconut source)
    "skipWhile",  #386 (line in Coconut source)
    "skipSpace",  #387 (line in Coconut source)
    "scan",  #388 (line in Coconut source)
    "runScanner",  #389 (line in Coconut source)
    "takeText",  #390 (line in Coconut source)
    "takeLazyText",  #391 (line in Coconut source)
    "isEndOfLine",  #392 (line in Coconut source)
    "isHorizontalSpace",  #393 (line in Coconut source)
    "endOfLine",  #394 (line in Coconut source)
    "decimal",  #395 (line in Coconut source)
    "hexadecimal",  #396 (line in Coconut source)
    "signed",  #397 (line in Coconut source)
    "scientific",  #398 (line in Coconut source)
    "double",  #399 (line in Coconut source)
    "rational",  #400 (line in Coconut source)
    "Number",  #401 (line in Coconut source)
    "number", "_coconut_op_U2e_U2a_U3e", "_coconut_op_U3c_U2a_U2e"]  #402 (line in Coconut source)
