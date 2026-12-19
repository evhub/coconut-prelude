#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x327f46ca

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/base/read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Read type class: parsing values from Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from fractions import Fraction as _Fraction  #6 (line in Coconut source)

from prelude.util import readable_constructors  #8 (line in Coconut source)
from prelude.util import readable_infix_constructors  #8 (line in Coconut source)


class Read(T.Protocol):  #11 (line in Coconut source)
    """
    class Read a where
        readsPrec :: Int -> ReadS a
        readList :: ReadS [a]
    -- since Python can't dispatch on return types, read parses any Haskell
    --  syntax it knows: numbers, Chars and Strings (as strs), lists, tuples
    --  (with () as the empty tuple), Bools, Rationals ("n % d"), complex
    --  numbers ("re :+ im"), "fromList [...]" (as a dict or set), and the
    --  constructors of data types with deriving(Read), such as Maybe,
    --  Either, and Ordering (e.g. read("Just (-1)") == Just(-1)); read
    --  optionally takes the type to read, as in read("1", float) == 1.0
    """  #23 (line in Coconut source)


#: type ReadS a = String -> [(a, String)]
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    ReadS: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]'  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    ReadS = _coconut_type_alias('ReadS', '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #27 (line in Coconut source)



# Lexing:

_single_chars = ",;()[]{}_`"  #32 (line in Coconut source)
_symbol_chars = "!@#$%&*+./<=>?\\^|:-~"  #33 (line in Coconut source)


def _is_id_char(c: str) -> bool:  #36 (line in Coconut source)
    return c.isalnum() or c in "_'"  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_id_char)  #36 (line in Coconut source)


def _span(pred: _coconut.typing.Callable[[str], bool], s: str) -> (_coconut.typing.Tuple[str, str]):  #40 (line in Coconut source)
    _coconut_where_n_0 = ((len)((tuple)((takewhile)(pred, s))))  #42 (line in Coconut source)


    return (s[:_coconut_where_n_0], s[_coconut_where_n_0:])  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #40 (line in Coconut source)


def lexDigits(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #50 (line in Coconut source)
    """
    import Numeric
    lexDigits :: ReadS String
    """  #54 (line in Coconut source)
    _coconut_where_ds_0, _coconut_where_rest_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #56 (line in Coconut source)


    return [(_coconut_where_ds_0, _coconut_where_rest_0),] if _coconut_where_ds_0 else []  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexDigits)  #50 (line in Coconut source)


def _lex_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #59 (line in Coconut source)
    if s[:1] in ("e", "E") and s[:1]:  #60 (line in Coconut source)
        signed = [(s[0] + s[1] + ds, u) for ds, u in lexDigits(s[2:])] if s[1:2] in ("+", "-") and s[1:2] else []  #61 (line in Coconut source)
        unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #62 (line in Coconut source)
        return (signed + unsigned) or [("", s),]  #63 (line in Coconut source)
    return [("", s),]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lex_exp)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _lex_frac_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #67 (line in Coconut source)
    if s[:1] == "." and s[1:2].isdigit():  #68 (line in Coconut source)
        return [("." + ds + e, u) for ds, t in lexDigits(s[1:]) for e, u in _lex_exp(t)]  #69 (line in Coconut source)
    return _coconut_tail_call(_lex_exp, s)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lex_frac_exp)  #67 (line in Coconut source)


_ascii_names: T.Tuple[str, ...] = ("NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT", "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB", "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US", "SP", "DEL")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)

_simple_escapes: T.Dict[str, str] = {"a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t", "v": "\v", "\\": "\\", '"': '"', "'": "'"}  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def readLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #93 (line in Coconut source)
    """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #99 (line in Coconut source)
    if not s:  #100 (line in Coconut source)
        return []  #101 (line in Coconut source)
    if s[0] != "\\":  #102 (line in Coconut source)
        return [(s[0], s[1:]),]  #103 (line in Coconut source)
    esc = s[1:]  #104 (line in Coconut source)
    if esc[:1] in _simple_escapes and esc[:1]:  #105 (line in Coconut source)
        return [(_simple_escapes[esc[0]], esc[1:]),]  #106 (line in Coconut source)
    if esc[:1] == "^" and len(esc) >= 2 and "@" <= esc[1] <= "_":  #107 (line in Coconut source)
        return [(chr(ord(esc[1]) - 64), esc[2:]),]  #108 (line in Coconut source)
    if esc[:1].isdigit():  #109 (line in Coconut source)
        ds, rest = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), esc)  #110 (line in Coconut source)
        return [(chr(int(ds)), rest),]  #111 (line in Coconut source)
    if esc[:1] == "x":  #112 (line in Coconut source)
        hex_ds, hex_rest = _span(lambda c: c in "0123456789abcdefABCDEF", esc[1:])  #113 (line in Coconut source)
        return [(chr(int(hex_ds, 16)), hex_rest),] if hex_ds else []  #114 (line in Coconut source)
    if esc[:1] == "o":  #115 (line in Coconut source)
        oct_ds, oct_rest = _span(lambda c: c in "01234567", esc[1:])  #116 (line in Coconut source)
        return [(chr(int(oct_ds, 8)), oct_rest),] if oct_ds else []  #117 (line in Coconut source)
# longest match first, so that SOH isn't read as SO followed by H
    return _coconut_tail_call((_coconut_complex_partial(next, {1: []}, 2, ())), (map)(lambda i_name: [(chr(i_name[0]) if i_name[1] not in ("SP", "DEL") else " " if i_name[1] == "SP" else "\x7f", esc[len(i_name[1]):]),], (filter)(lambda i_name: esc.startswith(i_name[1]), sorted(enumerate(_ascii_names), key=_coconut_base_compose((_coconut.operator.itemgetter((1))), (len, 0, False)), reverse=True))))  # type: ignore  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readLitChar)  #93 (line in Coconut source)


def lexLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #127 (line in Coconut source)
    """
    import Data.Char
    lexLitChar :: ReadS String
    -- like readLitChar, but returns the unprocessed text of the character
    """  #132 (line in Coconut source)
    return [(s[:len(s) - len(rest)], rest) for _, rest in readLitChar(s)]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexLitChar)  #127 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _read_string_body(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #136 (line in Coconut source)
    """Read the rest of a string literal after its opening quote."""  #137 (line in Coconut source)

    @_coconut_tco  #139 (line in Coconut source)
    def go(acc: T.Tuple[str, ...], rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #139 (line in Coconut source)
        while True:  #139 (line in Coconut source)
            if not rest:  #140 (line in Coconut source)
                return []  #141 (line in Coconut source)
            if rest[0] == '"':  #142 (line in Coconut source)
                return [("".join(acc), rest[1:]),]  #143 (line in Coconut source)
            if rest.startswith("\\&"):  #144 (line in Coconut source)
                try:  #145 (line in Coconut source)
                    _coconut_tre_check_0 = go is _coconut_recursive_func_0  #145 (line in Coconut source)
                except _coconut.NameError:  #145 (line in Coconut source)
                    _coconut_tre_check_0 = False  #145 (line in Coconut source)
                if _coconut_tre_check_0:  #145 (line in Coconut source)
                    (acc, rest,) = (acc, rest[2:],)  #145 (line in Coconut source)
                    continue  #145 (line in Coconut source)
                else:  #145 (line in Coconut source)
                    return _coconut_tail_call(go, acc, rest[2:])  #145 (line in Coconut source)

            if rest[:1] == "\\" and rest[1:2].isspace() and rest[1:2]:  #146 (line in Coconut source)
# a string gap
                gap_end = rest.find("\\", 1)  #148 (line in Coconut source)
                if gap_end >= 0:  #149 (line in Coconut source)
                    try:  #149 (line in Coconut source)
                        _coconut_tre_check_0 = go is _coconut_recursive_func_0  #149 (line in Coconut source)
                    except _coconut.NameError:  #149 (line in Coconut source)
                        _coconut_tre_check_0 = False  #149 (line in Coconut source)
                    if _coconut_tre_check_0:  #149 (line in Coconut source)
                        (acc, rest,) = (acc, rest[gap_end + 1:],)  #149 (line in Coconut source)
                        continue  #149 (line in Coconut source)
                    else:  #149 (line in Coconut source)
                        return _coconut_tail_call(go, acc, rest[gap_end + 1:])  #149 (line in Coconut source)

                return []  #149 (line in Coconut source)
            _coconut_match_to_0 = readLitChar(rest)  #150 (line in Coconut source)
            _coconut_match_check_0 = False  #150 (line in Coconut source)
            _coconut_match_temp_0 = False  #150 (line in Coconut source)
            _coconut_match_temp_1 = False  #150 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #150 (line in Coconut source)
            _coconut_match_set_name_rest2 = _coconut_sentinel  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                c = _coconut_sentinel  #150 (line in Coconut source)
                rest2 = _coconut_sentinel  #150 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #150 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)  #150 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_to_0[0]  #150 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #150 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)  #150 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_2[0]  #150 (line in Coconut source)
                    _coconut_match_set_name_rest2 = _coconut_match_temp_2[1]  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                if _coconut_match_set_name_c is not _coconut_sentinel:  #150 (line in Coconut source)
                    c = _coconut_match_set_name_c  #150 (line in Coconut source)
                if _coconut_match_set_name_rest2 is not _coconut_sentinel:  #150 (line in Coconut source)
                    rest2 = _coconut_match_set_name_rest2  #150 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0 or _coconut_match_temp_1):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(c, rest2)] in readLitChar(rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                try:  #151 (line in Coconut source)
                    _coconut_tre_check_0 = go is _coconut_recursive_func_0  #151 (line in Coconut source)
                except _coconut.NameError:  #151 (line in Coconut source)
                    _coconut_tre_check_0 = False  #151 (line in Coconut source)
                if _coconut_tre_check_0:  #151 (line in Coconut source)
                    (acc, rest,) = (acc + (c,), rest2,)  #151 (line in Coconut source)
                    continue  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    return _coconut_tail_call(go, acc + (c,), rest2)  #151 (line in Coconut source)

            return []  #152 (line in Coconut source)
            return None  #139 (line in Coconut source)

    _coconut_recursive_func_0 = go  #139 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut})  #139 (line in Coconut source)


    return _coconut_tail_call(go, (), s)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_string_body)  #136 (line in Coconut source)


def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #157 (line in Coconut source)
    """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #162 (line in Coconut source)
    stripped = s.lstrip()  #163 (line in Coconut source)
    if not stripped:  #164 (line in Coconut source)
        return [("", ""),]  #165 (line in Coconut source)
    c, rest = stripped[0], stripped[1:]  #166 (line in Coconut source)
    if c == "'":  #167 (line in Coconut source)
        return [("'" + ch + "'", t[1:]) for ch, t in lexLitChar(rest) if ch != "'" and t[:1] == "'"]  #168 (line in Coconut source)
    if c == '"':  #173 (line in Coconut source)
        return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body(rest)]  #174 (line in Coconut source)
    if c in _single_chars:  #178 (line in Coconut source)
        return [(c, rest),]  #179 (line in Coconut source)
    if c in _symbol_chars:  #180 (line in Coconut source)
        sym, sym_t = _span(lambda x: x in _symbol_chars, rest)  #181 (line in Coconut source)
        return [(c + sym, sym_t),]  #182 (line in Coconut source)
    if c.isalpha():  #183 (line in Coconut source)
        name, name_t = _span(_is_id_char, rest)  #184 (line in Coconut source)
        return [(c + name, name_t),]  #185 (line in Coconut source)
    if c.isdigit():  #186 (line in Coconut source)
        if c == "0" and rest[:1] in ("x", "X", "o", "O", "b", "B") and rest[:1]:  #187 (line in Coconut source)
            base_digits = {"x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}[rest[0].lower()]  #188 (line in Coconut source)
            base_ds, base_t = _span(lambda x: x in base_digits, rest[1:])  #189 (line in Coconut source)
            if base_ds:  #190 (line in Coconut source)
                return [(c + rest[0] + base_ds, base_t),]  #191 (line in Coconut source)
        ds, t = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), rest)  #192 (line in Coconut source)
        return [(c + ds + fe, u) for fe, u in _lex_frac_exp(t)]  #193 (line in Coconut source)
    return []  #194 (line in Coconut source)


# Parsing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lex)  #157 (line in Coconut source)


def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #200 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #201 (line in Coconut source)
    _coconut_match_to_1 = lex(s)  #202 (line in Coconut source)
    _coconut_match_check_1 = False  #202 (line in Coconut source)
    _coconut_match_temp_3 = False  #202 (line in Coconut source)
    _coconut_match_temp_4 = False  #202 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #202 (line in Coconut source)
    if TYPE_CHECKING:  #202 (line in Coconut source)
        rest = _coconut_sentinel  #202 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_1) == 1):  #202 (line in Coconut source)
        _coconut_match_temp_3 = _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)  #202 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_to_1[0]  #202 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[0] == token):  #202 (line in Coconut source)
            _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #202 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #202 (line in Coconut source)
            _coconut_match_check_1 = True  #202 (line in Coconut source)
    if _coconut_match_check_1:  #202 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #202 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #202 (line in Coconut source)
    if _coconut_match_check_1 and (_coconut_match_temp_3 or _coconut_match_temp_4):  #202 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)
    if _coconut_match_check_1:  #202 (line in Coconut source)
        return rest  #203 (line in Coconut source)
    return None  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #200 (line in Coconut source)


def _read_number_token(token: str) -> T.Any:  #207 (line in Coconut source)
    if token[:2].lower() in ("0x", "0o", "0b"):  #208 (line in Coconut source)
        return int(token, 0)  #209 (line in Coconut source)
    if any((c in token for c in ".eE")):  #210 (line in Coconut source)
        return float(token)  #211 (line in Coconut source)
    return int(token)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_number_token)  #207 (line in Coconut source)


def _read_sequence(s: str, close: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #215 (line in Coconut source)
    """Read comma-separated values up to close (after the opening bracket)."""  #216 (line in Coconut source)
    after_close = _expect(close, s)  #217 (line in Coconut source)
    if after_close is not None:  #218 (line in Coconut source)
        return [([], after_close),]  #219 (line in Coconut source)

    def rest_items(acc: T.Tuple[T.Any, ...], t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #221 (line in Coconut source)
        end = _expect(close, t)  #222 (line in Coconut source)
        if end is not None:  #223 (line in Coconut source)
            return [(list(acc), end),]  #224 (line in Coconut source)
        after_comma = _expect(",", t)  #225 (line in Coconut source)
        if after_comma is None:  #226 (line in Coconut source)
            return []  #227 (line in Coconut source)
        return [r for x, u in readsPrec(0, after_comma) for r in rest_items(acc + (x,), u)]  #228 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rest_items, None, {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut})  #221 (line in Coconut source)


    return [r for x, t in readsPrec(0, s) for r in rest_items((x,), t)]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #215 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _read_constructor_args(con: T.Any, n: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #233 (line in Coconut source)
    def go(acc: T.Tuple[T.Any, ...], t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #234 (line in Coconut source)
        if len(acc) == n:  #235 (line in Coconut source)
            return [(con(*acc), t),]  #236 (line in Coconut source)
        return [r for x, u in readsPrec(11, t) for r in go(acc + (x,), u)]  #237 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut})  #234 (line in Coconut source)


    return _coconut_tail_call(go, (), s)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_constructor_args)  #233 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _read_record(con: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #242 (line in Coconut source)
    """Read the {field = value, ...} part of record syntax."""  #243 (line in Coconut source)
    fields = con._fields  #244 (line in Coconut source)

    def go(acc: T.Tuple[T.Any, ...], t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #246 (line in Coconut source)
        sep = _expect("}" if len(acc) == len(fields) else ("{" if not acc else ","), t)  #247 (line in Coconut source)
        if sep is None:  #248 (line in Coconut source)
            return []  #249 (line in Coconut source)
        if len(acc) == len(fields):  #250 (line in Coconut source)
            return [(con(*acc), sep),]  #251 (line in Coconut source)
        after_name = _expect(fields[len(acc)], sep)  #252 (line in Coconut source)
        after_eq = None if after_name is None else _expect("=", after_name)  #253 (line in Coconut source)
        if after_eq is None:  #254 (line in Coconut source)
            return []  #255 (line in Coconut source)
        return [r for x, u in readsPrec(0, after_eq) for r in go(acc + (x,), u)]  #256 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut})  #246 (line in Coconut source)


    return _coconut_tail_call(go, (), s)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_record)  #242 (line in Coconut source)


def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #261 (line in Coconut source)
    results: T.List[T.Any] = []  #262 (line in Coconut source)
    for token, rest in lex(s):  #263 (line in Coconut source)
        if not token:  #264 (line in Coconut source)
            return []  #265 (line in Coconut source)
        if token == "(":  #266 (line in Coconut source)
            end = _expect(")", rest)  #267 (line in Coconut source)
            if end is not None:  #268 (line in Coconut source)
                return [((), end),]  #269 (line in Coconut source)
            return [(items[0] if len(items) == 1 else tuple(items), t) for items, t in _read_sequence(rest, ")")]  #270 (line in Coconut source)
        if token == "[":  #274 (line in Coconut source)
            return _read_sequence(rest, "]")  #275 (line in Coconut source)
        if token[0].isdigit():  #276 (line in Coconut source)
            return [(_read_number_token(token), rest),]  #277 (line in Coconut source)
        if token == "-" and d <= 6:  #278 (line in Coconut source)
            return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #279 (line in Coconut source)
        if token[0] == '"':  #280 (line in Coconut source)
            return ((list)((map)(lambda vt: (vt[0], rest), [(val, "") for val, _ in _read_string_body(token[1:])])))  #281 (line in Coconut source)
        if token[0] == "'":  #286 (line in Coconut source)
            return [(c, rest) for c, _ in readLitChar(token[1:-1])]  #287 (line in Coconut source)
        if token in ("True", "False"):  #288 (line in Coconut source)
            return [(token == "True", rest),]  #289 (line in Coconut source)
        if token == "fromList" and d <= 10:  #290 (line in Coconut source)
            return [(dict(items) if all(((isinstance)(i, tuple) and len(i) == 2 for i in items)) else set(items), t) for items, t in readsPrec(11, rest) if (isinstance)(items, list)]  #291 (line in Coconut source)
        if token in ("NaN", "Infinity"):  #296 (line in Coconut source)
            return [(float(token.lower().replace("infinity", "inf")), rest),]  #297 (line in Coconut source)
        if token in readable_constructors:  #298 (line in Coconut source)
            return [r for con in readable_constructors[token] for r in _read_constructor(d, con, rest)]  #299 (line in Coconut source)
    return results  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #261 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #303 (line in Coconut source)
    n = len(con._fields)  #304 (line in Coconut source)
    if n == 0:  #305 (line in Coconut source)
        return [(con(), rest),]  #306 (line in Coconut source)
    if getattr(con, "__record_syntax__", False) and d <= 11:  #307 (line in Coconut source)
        return _coconut_tail_call(_read_record, con, rest)  #308 (line in Coconut source)
    if d <= 10:  #309 (line in Coconut source)
        return _coconut_tail_call(_read_constructor_args, con, n, rest)  #310 (line in Coconut source)
    return []  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_constructor)  #303 (line in Coconut source)


def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #314 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #318 (line in Coconut source)
    atoms = _read_atom(d, s)  #319 (line in Coconut source)

    def with_ops(x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #321 (line in Coconut source)
        if d <= 7 and (isinstance)(x, int):  #322 (line in Coconut source)
            after_ratio = _expect("%", t)  #323 (line in Coconut source)
            if after_ratio is not None:  #324 (line in Coconut source)
                return [(_Fraction(x, y), u) for y, u in _read_atom(8, after_ratio) if (isinstance)(y, int)]  #325 (line in Coconut source)
        if d <= 6 and (isinstance)(x, (int, float)):  #326 (line in Coconut source)
            after_complex = _expect(":+", t)  #327 (line in Coconut source)
            if after_complex is not None:  #328 (line in Coconut source)
                return [(complex(x, y), u) for y, u in readsPrec(7, after_complex) if (isinstance)(y, (int, float))]  #329 (line in Coconut source)
        for op, (prec, con) in readable_infix_constructors.items():  #330 (line in Coconut source)
            after_op = _expect(op, t) if d <= prec else None  #331 (line in Coconut source)
            if after_op is not None:  #332 (line in Coconut source)
                return [(con(x, y), u) for y, u in readsPrec(prec + 1, after_op)]  #333 (line in Coconut source)
        return [(x, t),]  #334 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_ops, None, {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut})  #321 (line in Coconut source)


    parens = [(x, u) for x, t in readsPrec(0, inner) for u in (_expect(")", t),) if u is not None] if (inner := _expect("(", s)) is not None else []  #336 (line in Coconut source)
    return [r for x, t in atoms for r in with_ops(x, t)] or parens  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #314 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #345 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #348 (line in Coconut source)
    return _coconut_tail_call(readsPrec, 0, s)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #345 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #352 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #352 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #357 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #359 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #360 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #359 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #362 (line in Coconut source)
        return [(x, u) for s in (_expect("(", r),) if s is not None for x, t in optional(s) for u in (_expect(")", t),) if u is not None]  #362 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #362 (line in Coconut source)


    return mandatory_ if mandatory else optional  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #352 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #371 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #374 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def _convert(x: T.Any, typ: T.Any) -> T.Any:  #378 (line in Coconut source)
    if typ is None:  #379 (line in Coconut source)
        return x  #380 (line in Coconut source)
    if (issubclass)(typ, float) and (isinstance)(x, int) and not (isinstance)(x, bool):  #381 (line in Coconut source)
        return float(x)  #382 (line in Coconut source)
    if (issubclass)(typ, complex) and (isinstance)(x, (int, float)) and not (isinstance)(x, bool):  #383 (line in Coconut source)
        return _coconut_tail_call(complex, x)  #384 (line in Coconut source)
    if (issubclass)(typ, _Fraction) and (isinstance)(x, int) and not (isinstance)(x, bool):  #385 (line in Coconut source)
        return _coconut_tail_call(_Fraction, x)  #386 (line in Coconut source)
    if (issubclass)(typ, str) and (isinstance)(x, str):  #387 (line in Coconut source)
        return x  #388 (line in Coconut source)
    if not (isinstance)(x, typ):  #389 (line in Coconut source)
        raise ValueError("Prelude.read: no parse (expected " + typ.__name__ + " but got " + repr(x) + ")")  #390 (line in Coconut source)
    return x  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #378 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def read(s: str, typ: T.Any=None) -> T.Any:  #394 (line in Coconut source)
    """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting numbers if necessary
    --  (e.g. read("1", float) == 1.0)
    """  #400 (line in Coconut source)
    parses = [x for x, t in reads(s) if lex(t) == [("", ""),]]  #401 (line in Coconut source)
    if not parses:  #402 (line in Coconut source)
        raise ValueError("Prelude.read: no parse")  #403 (line in Coconut source)
    if len(parses) > 1:  #404 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #405 (line in Coconut source)
    return _coconut_tail_call(_convert, parses[0], typ)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #394 (line in Coconut source)


__all__ = ["Read", "ReadS", "lexDigits", "readLitChar", "lexLitChar", "lex", "readsPrec", "reads", "readParen", "readList", "read"]  #409 (line in Coconut source)
