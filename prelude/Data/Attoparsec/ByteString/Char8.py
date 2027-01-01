#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3de0c3b

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Data/Attoparsec/ByteString/Char8.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Attoparsec.ByteString.Char8 (the attoparsec package): fast parsers of
bytes that hold text in ASCII, or in an 8-bit encoding such as ISO-8859-1, and
might arrive in pieces.

    from prelude.Data.Attoparsec.ByteString.Char8 import *
    from prelude import operator *>, operator <*

    header = takeTill((.==":")).__bind__(name => (
        string(b":") *> skipSpace *> takeTill(isEndOfLine_) <* endOfLine
    ).__fmap__(value => (name, value)))

The characters are strs, and the text is bytes. Data.Attoparsec.Text explains
how to parse input a piece at a time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
from fractions import Fraction as _Fraction  #18 (line in Coconut source)

from prelude.base.classes import seqAl  #20 (line in Coconut source)
from prelude.base.classes import seqAr  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Attoparsec.Combinator")  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Attoparsec.Combinator import *  # NOQA (re-exported)  #22 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Attoparsec.Combinator import _coconut_op_U3c_U3f_U3e  #23 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Parser  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import IResult  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Fail  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Partial  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Done  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import asParser  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import compareResults  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import eitherResult  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import match_  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import maybeResult  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parse  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseOnly  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseTest  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseWith  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import string  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _class_members  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _element  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _int_or_float  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _number_parser  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _peek  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _peek_now  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _reader  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _scanner  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _signed  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _take_while  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _take_while1  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _unsigned_bytes  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import take  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeByteString  #54 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeLazyByteString  #54 (line in Coconut source)
from prelude.Data.Char import isDigit  #55 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #55 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #56 (line in Coconut source)
from prelude.Data.Scientific import toRealFloat  #56 (line in Coconut source)


Result = IResult  #61 (line in Coconut source)


# Characters:


@_coconut_tco  #67 (line in Coconut source)
def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parser[str]:  #67 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parser Char
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(_element)(pred, "satisfy", chr)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def char(c: str) -> Parser[str]:  #74 (line in Coconut source)
    """
    char :: Char -> Parser Char
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy((_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ()))), c)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def notChar(c: str) -> Parser[str]:  #81 (line in Coconut source)
    """
    notChar :: Char -> Parser Char
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy((_coconut_complex_partial(_coconut.operator.ne, {1: c}, 2, ()))), "not " + c)  #85 (line in Coconut source)


#: anyChar :: Parser Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(notChar)  #81 (line in Coconut source)


anyChar: Parser[str] = satisfy(const(True))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def char8(c: str) -> Parser[int]:  #92 (line in Coconut source)
    """
    char8 :: Char -> Parser Word8
    -- char, giving a Word8
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(char(c).__fmap__)(ord)  #97 (line in Coconut source)


#: digit :: Parser Char
#: -- one of 0 to 9
if not TYPE_CHECKING: _coconut_lazy_annotate_def(char8)  #92 (line in Coconut source)


digit: Parser[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


#: peekChar :: Parser (Maybe Char)
#: -- the next character, or Nothing at the end, without reading it
peekChar: Parser[Maybe[str]] = _reader(_coconut_partial(_peek, chr))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

#: peekChar' :: Parser Char
#: -- the next character, without reading it; fails at the end
peekChar_: Parser[str] = _reader(_coconut_partial(_peek_now, chr))  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


def inClass(spec: str) -> _coconut.typing.Callable[[str], bool]:  #114 (line in Coconut source)
    """
    inClass :: String -> Char -> Bool
    -- whether a character is one of those in spec, which can have ranges:
    --  inClass("a-zA-Z_"). (To include a -, put it first or last.)
    """  #119 (line in Coconut source)
    members = _class_members(spec)  #120 (line in Coconut source)
    return lambda c: c in members  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inClass)  #114 (line in Coconut source)


def notInClass(spec: str) -> _coconut.typing.Callable[[str], bool]:  #124 (line in Coconut source)
    """
    notInClass :: String -> Char -> Bool
    """  #127 (line in Coconut source)
    members = _class_members(spec)  #128 (line in Coconut source)
    return lambda c: c not in members  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notInClass)  #124 (line in Coconut source)


def isAlpha_ascii(c: str) -> bool:  #132 (line in Coconut source)
    """
    isAlpha_ascii :: Char -> Bool
    """  #135 (line in Coconut source)
    return "a" <= c <= "z" or "A" <= c <= "Z"  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAlpha_ascii)  #132 (line in Coconut source)


_not_letters = _class_members("\xa7\xa9\xab-\xb3\xb6\xb7\xb9\xbb\xbf\xd7\xf7")  #139 (line in Coconut source)


def isAlpha_iso8859_15(c: str) -> bool:  #142 (line in Coconut source)
    """
    isAlpha_iso8859_15 :: Char -> Bool
    """  #145 (line in Coconut source)
    return isAlpha_ascii(c) or c >= "\xa6" and c not in _not_letters  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAlpha_iso8859_15)  #142 (line in Coconut source)


def isSpace(c: str) -> bool:  #149 (line in Coconut source)
    """
    isSpace :: Char -> Bool
    -- (only the ASCII ones)
    """  #153 (line in Coconut source)
    return c == " " or "\t" <= c <= "\r"  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSpace)  #149 (line in Coconut source)


def isDigit_w8(w: int) -> bool:  #157 (line in Coconut source)
    """
    isDigit_w8 :: Word8 -> Bool
    """  #160 (line in Coconut source)
    return 48 <= w <= 57  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDigit_w8)  #157 (line in Coconut source)


def isSpace_w8(w: int) -> bool:  #164 (line in Coconut source)
    """
    isSpace_w8 :: Word8 -> Bool
    """  #167 (line in Coconut source)
    return w == 32 or 9 <= w <= 13  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSpace_w8)  #164 (line in Coconut source)


def isEndOfLine(w: int) -> bool:  #171 (line in Coconut source)
    """
    isEndOfLine :: Word8 -> Bool
    """  #174 (line in Coconut source)
    return w in b"\r\n"  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEndOfLine)  #171 (line in Coconut source)


def isHorizontalSpace(w: int) -> bool:  #178 (line in Coconut source)
    """
    isHorizontalSpace :: Word8 -> Bool
    """  #181 (line in Coconut source)
    return w in b" \t"  #182 (line in Coconut source)


#: letter_ascii :: Parser Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isHorizontalSpace)  #178 (line in Coconut source)


letter_ascii: Parser[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha_ascii), "letter_ascii")  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)
#: letter_iso8859_15 :: Parser Char
letter_iso8859_15: Parser[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha_iso8859_15), "letter_iso8859_15")  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)
#: space :: Parser Char
space: Parser[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


# ByteStrings:


@_coconut_tco  #196 (line in Coconut source)
def stringCI(s: bytes) -> Parser[bytes]:  #196 (line in Coconut source)
    """
    stringCI :: ByteString -> Parser ByteString
    -- s, regardless of the case of any ASCII letters; gives the text as it
    --  was in the input
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_lowered, s.lower()))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringCI)  #196 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _lowered(target: bytes, buf: bytes, start: int, done: bool) -> T.Any:  #205 (line in Coconut source)
    found = buf[start:start + len(target)]  #206 (line in Coconut source)
    if found.lower() == target:  #207 (line in Coconut source)
        return _coconut_tail_call_of(Right)((found, start + len(target)))  #208 (line in Coconut source)
    more = len(found) < len(target) and target.startswith(found.lower())  #209 (line in Coconut source)
    if more:  #210 (line in Coconut source)
        return _coconut_partial(_lowered, target)  #210 (line in Coconut source)
    return _coconut_tail_call_of(Left)("string")  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lowered)  #205 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[str], bool]) -> Parser[bytes]:  #213 (line in Coconut source)
    """
    takeWhile :: (Char -> Bool) -> Parser ByteString
    -- the longest run of characters that pred holds for, which can be empty
    --  (so many(takeWhile(...)) never ends)
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_take_while)(_coconut_base_compose(chr, (pred, 0, False)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #213 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def takeWhile1(pred: _coconut.typing.Callable[[str], bool]) -> Parser[bytes]:  #222 (line in Coconut source)
    """
    takeWhile1 :: (Char -> Bool) -> Parser ByteString
    -- takeWhile, but fails if there isn't at least one
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(_take_while1)(_coconut_base_compose(chr, (pred, 0, False)))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def takeTill(pred: _coconut.typing.Callable[[str], bool]) -> Parser[bytes]:  #230 (line in Coconut source)
    """
    takeTill :: (Char -> Bool) -> Parser ByteString
    -- everything before the first character that pred holds for
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_take_while)(_coconut_base_compose(chr, (pred, 0, False), ((_coconut.operator.not_), 0, False)))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTill)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def skipWhile(pred: _coconut.typing.Callable[[str], bool]) -> Parser[Unit]:  #238 (line in Coconut source)
    """
    skipWhile :: (Char -> Bool) -> Parser ()
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_take_while(_coconut_base_compose(chr, (pred, 0, False))).__fmap__)(const(()))  #242 (line in Coconut source)


#: skipSpace :: Parser ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipWhile)  #238 (line in Coconut source)


skipSpace: Parser[Unit] = skipWhile(isSpace)  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def scan(state: _coconut_typevar_S_0, func: _coconut.typing.Callable[[_coconut_typevar_S_0, str], Maybe[_coconut_typevar_S_0]]) -> Parser[bytes]:  #249 (line in Coconut source)
    """
    scan :: s -> (s -> Char -> Maybe s) -> Parser ByteString
    -- characters for as long as func gives a new state for them
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(_scanner(state, lambda s, w: func(s, chr(w))).__fmap__)(_coconut.operator.itemgetter((0)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #249 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def runScanner(state: _coconut_typevar_S_1, func: _coconut.typing.Callable[[_coconut_typevar_S_1, str], Maybe[_coconut_typevar_S_1]]) -> Parser[(_coconut.typing.Tuple[bytes, _coconut_typevar_S_1])]:  #257 (line in Coconut source)
    """
    runScanner :: s -> (s -> Char -> Maybe s) -> Parser (ByteString, s)
    -- scan, with the last state
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(_scanner)(state, lambda s, w: func(s, chr(w)))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runScanner)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _coconut_op_U2e_U2a_U3e(s: bytes, p: Parser[T.Any]) -> Parser[T.Any]:  #265 (line in Coconut source)
    """
    (.*>) :: ByteString -> Parser a -> Parser a
    -- p after s
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(asParser)((seqAr)(string(s), p))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2a_U3e)  #265 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _coconut_op_U3c_U2a_U2e(p: Parser[T.Any], s: bytes) -> Parser[T.Any]:  #273 (line in Coconut source)
    """
    (<*.) :: Parser a -> ByteString -> Parser a
    -- p before s
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(asParser)((seqAl)(p, string(s)))  #278 (line in Coconut source)


#: endOfLine :: Parser ()
#: -- "\n" or "\r\n"
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U2e)  #273 (line in Coconut source)


endOfLine: Parser[Unit] = string(b"\n").__alt__(string(b"\r\n")).__fmap__(const(()))  #283 (line in Coconut source)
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


scientific: Parser[Scientific] = _number_parser(_unsigned_bytes, chr)  #312 (line in Coconut source)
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
    "char",  #369 (line in Coconut source)
    "notChar",  #370 (line in Coconut source)
    "anyChar",  #371 (line in Coconut source)
    "char8",  #372 (line in Coconut source)
    "digit",  #373 (line in Coconut source)
    "peekChar",  #374 (line in Coconut source)
    "peekChar_",  #375 (line in Coconut source)
    "inClass",  #376 (line in Coconut source)
    "notInClass",  #377 (line in Coconut source)
    "isAlpha_ascii",  #378 (line in Coconut source)
    "isAlpha_iso8859_15",  #379 (line in Coconut source)
    "isSpace",  #380 (line in Coconut source)
    "isDigit_w8",  #381 (line in Coconut source)
    "isSpace_w8",  #382 (line in Coconut source)
    "isEndOfLine",  #383 (line in Coconut source)
    "isHorizontalSpace",  #384 (line in Coconut source)
    "letter_ascii",  #385 (line in Coconut source)
    "letter_iso8859_15",  #386 (line in Coconut source)
    "space",  #387 (line in Coconut source)
    "stringCI",  #388 (line in Coconut source)
    "takeWhile",  #389 (line in Coconut source)
    "takeWhile1",  #390 (line in Coconut source)
    "takeByteString",  #391 (line in Coconut source)
    "takeLazyByteString",  #392 (line in Coconut source)
    "takeTill",  #393 (line in Coconut source)
    "skipWhile",  #394 (line in Coconut source)
    "skipSpace",  #395 (line in Coconut source)
    "scan",  #396 (line in Coconut source)
    "runScanner",  #397 (line in Coconut source)
    "endOfLine",  #398 (line in Coconut source)
    "decimal",  #399 (line in Coconut source)
    "hexadecimal",  #400 (line in Coconut source)
    "signed",  #401 (line in Coconut source)
    "scientific",  #402 (line in Coconut source)
    "double",  #403 (line in Coconut source)
    "rational",  #404 (line in Coconut source)
    "Number",  #405 (line in Coconut source)
    "number", "_coconut_op_U2e_U2a_U3e", "_coconut_op_U3c_U2a_U2e"]  #406 (line in Coconut source)
