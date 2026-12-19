#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59ef720d

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/base/show.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Show type class: converting values to Haskell syntax.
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
from decimal import Decimal as _Decimal  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #8 (line in Coconut source)
from collections.abc import Set as _Set  #8 (line in Coconut source)
from collections.abc import Iterable as _Iterable  #8 (line in Coconut source)

from prelude.base.classes import Polymorphic  #14 (line in Coconut source)
from prelude.base.classes import Pure  #14 (line in Coconut source)
from prelude.base.classes import Fail  #14 (line in Coconut source)
from prelude.base.classes import Mempty  #14 (line in Coconut source)
from prelude.base.classes import Empty  #14 (line in Coconut source)


class Show(T.Protocol):  #17 (line in Coconut source)
    """
    class Show a where
        showsPrec :: Int -> a -> ShowS
        show :: a -> String
        showList :: [a] -> ShowS
    -- show is overridden by either the __showsPrec__(self, d) method, which
    --  should return a ShowS, or the __show__(self) method, which should
    --  return a String; by default, data types are shown as constructor
    --  applications (e.g. show(Just(-1)) == "Just (-1)"), or in record
    --  syntax if the class sets __record_syntax__ = True (e.g.
    --  show(Sum(1)) == "Sum {getSum = 1}"), and Python's
    --  built-in types are shown in Haskell syntax (e.g. lists as
    --  "[1,2,3]", strs as Haskell string literals, None as "()", dicts as
    --  "fromList [(k,v)]", Fractions as "n % d", and complex numbers as
    --  "re :+ im")
    """  #33 (line in Coconut source)


#: type ShowS = String -> String
if TYPE_CHECKING:  #37 (line in Coconut source)
    ShowS: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str], str]'  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    ShowS = _coconut_type_alias('ShowS', '_coconut.typing.Callable[[str], str]', _coconut.globals())  #37 (line in Coconut source)



# Literals:

_char_escapes: T.Dict[str, str] = {"\\": "\\\\", "\n": "\\n", "\t": "\\t", "\r": "\\r", "\a": "\\a", "\b": "\\b", "\f": "\\f", "\v": "\\v", "\x00": "\\NUL", "\x7f": "\\DEL"}  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

_ascii_names: T.Tuple[str, ...] = ("NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT", "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB", "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


def _escape_char(c: str) -> str:  #62 (line in Coconut source)
    if c in _char_escapes:  #63 (line in Coconut source)
        return _char_escapes[c]  #64 (line in Coconut source)
    n = ord(c)  #65 (line in Coconut source)
    if n < 32:  #66 (line in Coconut source)
        return "\\" + _ascii_names[n]  #67 (line in Coconut source)
    if n > 126:  #68 (line in Coconut source)
        return "\\" + str(n)  #69 (line in Coconut source)
    return c  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape_char)  #62 (line in Coconut source)


def showLitString(s: str) -> str:  #73 (line in Coconut source)
    """
    The Haskell string literal for s, e.g. showLitString('a"b') == '"a\\"b"'.
    """  #76 (line in Coconut source)

    def go(acc: T.Tuple[str, ...], ic: (_coconut.typing.Tuple[int, str])) -> T.Tuple[str, ...]:  #78 (line in Coconut source)
        i, c = ic  #79 (line in Coconut source)
        escaped = '\\"' if c == '"' else _escape_char(c)  #80 (line in Coconut source)
# a numeric escape followed by a digit needs a \& separator, as does \SO followed by H
        needs_sep = (i > 0 and ((_escape_char(s[i - 1]).lstrip("\\").isdigit() and c.isdigit()) or (s[i - 1] == "\x0e" and c == "H")))  #82 (line in Coconut source)
        return acc + (("\\&" if needs_sep else "") + escaped,)  #87 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int})  #78 (line in Coconut source)


    return '"' + "".join(reduce(go, enumerate(s), ())) + '"'  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitString)  #73 (line in Coconut source)


def showLitChar(c: str) -> str:  #92 (line in Coconut source)
    """
    The Haskell character literal for c, e.g. showLitChar("'") == "'\\\\''".
    """  #95 (line in Coconut source)
    return "'" + ("\\'" if c == "'" else _escape_char(c)) + "'"  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitChar)  #92 (line in Coconut source)


def showFloat(x: float) -> str:  #99 (line in Coconut source)
    """
    Show a float as Haskell does: in fixed notation for 0.1 <= |x| < 10^7,
    and in scientific notation otherwise (e.g. "1.0e-2", "1.0e7").
    """  #103 (line in Coconut source)
    if x != x:  #104 (line in Coconut source)
        return "NaN"  #105 (line in Coconut source)
    if x in (float("inf"), float("-inf")):  #106 (line in Coconut source)
        return "Infinity" if x > 0 else "-Infinity"  #107 (line in Coconut source)
    if x == 0:  #108 (line in Coconut source)
        return "-0.0" if str(x).startswith("-") else "0.0"  #109 (line in Coconut source)
    sign = "-" if x < 0 else ""  #110 (line in Coconut source)
    digits_tuple = _Decimal(repr(abs(x))).normalize().as_tuple()  #111 (line in Coconut source)
    digits = "".join((str(d) for d in digits_tuple.digits))  #112 (line in Coconut source)
    exp10 = len(digits) + T.cast(int, digits_tuple.exponent)  # x = 0.digits * 10^exp10  #113 (line in Coconut source)
    if 0 <= exp10 <= 7:  #114 (line in Coconut source)
        int_part = digits[:exp10].ljust(exp10, "0") or "0"  #115 (line in Coconut source)
        frac_part = digits[exp10:] or "0"  #116 (line in Coconut source)
        return sign + int_part + "." + frac_part  #117 (line in Coconut source)
    return sign + digits[0] + "." + (digits[1:] or "0") + "e" + str(exp10 - 1)  #118 (line in Coconut source)


# showsPrec:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFloat)  #99 (line in Coconut source)


def _paren(cond: bool, s: str) -> str:  #124 (line in Coconut source)
    return "(" + s + ")" if cond else s  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #124 (line in Coconut source)


def _is_data(x: T.Any) -> bool:  #128 (line in Coconut source)
    return (isinstance)(x, tuple) and type(x) is not tuple and (hasattr)(x, "_fields")  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #128 (line in Coconut source)


def _show_items(items: _coconut.typing.Iterable[T.Any], open_: str, close: str) -> str:  #132 (line in Coconut source)
    return open_ + ",".join((showPrec(0, x) for x in items)) + close  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_items)  #132 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any], key: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #136 (line in Coconut source)
    """Sort xs by key (as Haskell's Map and Set always are), if the keys are comparable."""  #137 (line in Coconut source)
    try:  #138 (line in Coconut source)
        return sorted(xs, key=key)  #139 (line in Coconut source)
    except TypeError:  #140 (line in Coconut source)
        return list(xs)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #136 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def showPrec(d: int, x: T.Any) -> str:  #144 (line in Coconut source)
        """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #144 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_mark_as_match  #147 (line in Coconut source)
    def showPrec(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #144 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #144 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #144 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #144 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #144 (line in Coconut source)
        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #149 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #149 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                d = _coconut_sentinel  #149 (line in Coconut source)
                x = _coconut_sentinel  #149 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #149 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_0  #149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #149 (line in Coconut source)
                    d = _coconut_match_set_name_d  #149 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #149 (line in Coconut source)
                    x = _coconut_match_set_name_x  #149 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(x, "__showsPrec__")):  #149 (line in Coconut source)
                _coconut_match_check_0 = False  #149 (line in Coconut source)

            if _coconut_match_check_0:  #149 (line in Coconut source)

                    if TYPE_CHECKING:  #149 (line in Coconut source)
                        assert (hasattr)(x, "__showsPrec__")  #149 (line in Coconut source)
                    return _coconut_tail_call(x.__showsPrec__(d), "")  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #150 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                x = _coconut_sentinel  #150 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(x, "__show__")):  #150 (line in Coconut source)
                _coconut_match_check_0 = False  #150 (line in Coconut source)

            if _coconut_match_check_0:  #150 (line in Coconut source)

                    if TYPE_CHECKING:  #150 (line in Coconut source)
                        assert (hasattr)(x, "__show__")  #150 (line in Coconut source)
                    return _coconut_tail_call(x.__show__)  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #151 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #151 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                d = _coconut_sentinel  #151 (line in Coconut source)
                x = _coconut_sentinel  #151 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #151 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Polymorphic):  #151 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_3  #151 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #151 (line in Coconut source)
                    d = _coconut_match_set_name_d  #151 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #151 (line in Coconut source)
                    x = _coconut_match_set_name_x  #151 (line in Coconut source)

            if _coconut_match_check_0:  #151 (line in Coconut source)

                    return _coconut_tail_call(_show_polymorphic, d, x)  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #152 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #152 (line in Coconut source)
                if _coconut_match_args[1] is None:  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_0 = True  #152 (line in Coconut source)

            if _coconut_match_check_0:  #152 (line in Coconut source)

                    return "()"  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #153 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                x = _coconut_sentinel  #153 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, bool):  #153 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #153 (line in Coconut source)
                    x = _coconut_match_set_name_x  #153 (line in Coconut source)

            if _coconut_match_check_0:  #153 (line in Coconut source)

                    return "True" if x else "False"  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #154 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #154 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                d = _coconut_sentinel  #154 (line in Coconut source)
                x = _coconut_sentinel  #154 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #154 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, int):  #154 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_6  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #154 (line in Coconut source)
                    d = _coconut_match_set_name_d  #154 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #154 (line in Coconut source)
                    x = _coconut_match_set_name_x  #154 (line in Coconut source)

            if _coconut_match_check_0:  #154 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 6 and x < 0, str(x))  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #155 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                d = _coconut_sentinel  #155 (line in Coconut source)
                x = _coconut_sentinel  #155 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #155 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, float):  #155 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_8  #155 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #155 (line in Coconut source)
                    d = _coconut_match_set_name_d  #155 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                    x = _coconut_match_set_name_x  #155 (line in Coconut source)

            if _coconut_match_check_0:  #155 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 6 and (x < 0 or str(x).startswith("-")), showFloat(x))  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #156 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                d = _coconut_sentinel  #156 (line in Coconut source)
                x = _coconut_sentinel  #156 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #156 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, _Fraction):  #156 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_10  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #156 (line in Coconut source)
                    d = _coconut_match_set_name_d  #156 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #156 (line in Coconut source)
                    x = _coconut_match_set_name_x  #156 (line in Coconut source)

            if _coconut_match_check_0:  #156 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 7, showPrec(8, x.numerator) + " % " + showPrec(8, x.denominator))  #156 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #157 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #157 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                d = _coconut_sentinel  #157 (line in Coconut source)
                x = _coconut_sentinel  #157 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #157 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, complex):  #157 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_12  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #157 (line in Coconut source)
                    d = _coconut_match_set_name_d  #157 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)

            if _coconut_match_check_0:  #157 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 6, showPrec(7, x.real) + " :+ " + showPrec(7, x.imag))  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #158 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                x = _coconut_sentinel  #158 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, str):  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #158 (line in Coconut source)
                    x = _coconut_match_set_name_x  #158 (line in Coconut source)

            if _coconut_match_check_0:  #158 (line in Coconut source)

                    return _coconut_tail_call(showLitString, x)  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #159 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                d = _coconut_sentinel  #159 (line in Coconut source)
                x = _coconut_sentinel  #159 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #159 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_16):  #159 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_15  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #159 (line in Coconut source)
                    d = _coconut_match_set_name_d  #159 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #159 (line in Coconut source)
                    x = _coconut_match_set_name_x  #159 (line in Coconut source)

            if _coconut_match_check_0:  #159 (line in Coconut source)

                    return _coconut_tail_call(_show_data, d, x)  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                x = _coconut_sentinel  #160 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  #160 (line in Coconut source)
            if _coconut_match_check_0 and not ((isinstance)(x, tuple) and len(x) == 1):  #160 (line in Coconut source)
                _coconut_match_check_0 = False  #160 (line in Coconut source)

            if _coconut_match_check_0:  #160 (line in Coconut source)

                    if TYPE_CHECKING:  #160 (line in Coconut source)
                        assert (isinstance)(x, tuple) and len(x) == 1  #160 (line in Coconut source)
                    return "Solo " + showPrec(11, x[0])  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #161 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                x = _coconut_sentinel  #161 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, tuple):  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #161 (line in Coconut source)
                    x = _coconut_match_set_name_x  #161 (line in Coconut source)

            if _coconut_match_check_0:  #161 (line in Coconut source)

                    return _coconut_tail_call(_show_items, x, "(", ")")  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #162 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #162 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                d = _coconut_sentinel  #162 (line in Coconut source)
                x = _coconut_sentinel  #162 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #162 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _Mapping):  #162 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_19  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #162 (line in Coconut source)
                    d = _coconut_match_set_name_d  #162 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #162 (line in Coconut source)
                    x = _coconut_match_set_name_x  #162 (line in Coconut source)

            if _coconut_match_check_0:  #162 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 10, "fromList " + _show_items(_sorted_if_possible(x.items(), _coconut.operator.itemgetter((0))), "[", "]"))  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #165 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #165 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                d = _coconut_sentinel  #165 (line in Coconut source)
                x = _coconut_sentinel  #165 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #165 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, _Set):  #165 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_21  #165 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #165 (line in Coconut source)
                    d = _coconut_match_set_name_d  #165 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #165 (line in Coconut source)
                    x = _coconut_match_set_name_x  #165 (line in Coconut source)

            if _coconut_match_check_0:  #165 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 10, "fromList " + _show_items(_sorted_if_possible(x, ident), "[", "]"))  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #166 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                x = _coconut_sentinel  #166 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #166 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, (bytes, bytearray)):  #166 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_match_check_0:  #166 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #166 (line in Coconut source)
                    x = _coconut_match_set_name_x  #166 (line in Coconut source)

            if _coconut_match_check_0:  #166 (line in Coconut source)

                    return _coconut_tail_call(showLitString, x.decode("latin-1"))  #166 (line in Coconut source)

        if not _coconut_match_check_0:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #167 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                x = _coconut_sentinel  #167 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #167 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, _Iterable):  #167 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #167 (line in Coconut source)
                    x = _coconut_match_set_name_x  #167 (line in Coconut source)

            if _coconut_match_check_0:  #167 (line in Coconut source)

                    return _coconut_tail_call(_show_items, x, "[", "]")  #167 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #168 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                x = _coconut_sentinel  #168 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, (OSError, EOFError)):  #168 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #168 (line in Coconut source)
                    x = _coconut_match_set_name_x  #168 (line in Coconut source)

            if _coconut_match_check_0:  #168 (line in Coconut source)

                    from prelude.base.ioerror import _show_ioerror  #169 (line in Coconut source)
                    return _coconut_tail_call(_show_ioerror, x)  #170 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #171 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                x = _coconut_sentinel  #171 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #171 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #171 (line in Coconut source)
                    x = _coconut_match_set_name_x  #171 (line in Coconut source)

            if _coconut_match_check_0:  #171 (line in Coconut source)

                    return repr(x)  #171 (line in Coconut source)



        if _coconut_match_check_0 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showPrec:', _coconut_match_args)  #144 (line in Coconut source)




if TYPE_CHECKING:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def _show_data(d: int, x: T.Any) -> str:  #174 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_mark_as_match  #175 (line in Coconut source)
    def _show_data(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #174 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #174 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_1:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #176 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                x = _coconut_sentinel  #176 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #176 (line in Coconut source)
                    x = _coconut_match_set_name_x  #176 (line in Coconut source)
            if _coconut_match_check_1 and not (not tuple.__len__(x)):  #176 (line in Coconut source)
                _coconut_match_check_1 = False  #176 (line in Coconut source)

            if _coconut_match_check_1:  #176 (line in Coconut source)

                    if TYPE_CHECKING:  #176 (line in Coconut source)
                        assert not tuple.__len__(x)  #176 (line in Coconut source)
                    return type(x).__name__  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #177 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #177 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                d = _coconut_sentinel  #177 (line in Coconut source)
                x = _coconut_sentinel  #177 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #177 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_28  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #177 (line in Coconut source)
                    d = _coconut_match_set_name_d  #177 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #177 (line in Coconut source)
                    x = _coconut_match_set_name_x  #177 (line in Coconut source)
            if _coconut_match_check_1 and not (getattr(x, "__record_syntax__", False)):  #177 (line in Coconut source)
                _coconut_match_check_1 = False  #177 (line in Coconut source)

            if _coconut_match_check_1:  #177 (line in Coconut source)

                    if TYPE_CHECKING:  #177 (line in Coconut source)
                        assert getattr(x, "__record_syntax__", False)  #177 (line in Coconut source)
                    fields = zip(x._fields, tuple.__iter__(x))  #178 (line in Coconut source)
                    return _coconut_tail_call(_paren, d > 10, type(x).__name__ + " {" + ", ".join(("{_coconut_format_0} = {_coconut_format_1}".format(_coconut_format_0=(k), _coconut_format_1=(showPrec(0, v))) for k, v in fields)) + "}")  #179 (line in Coconut source)

        if not _coconut_match_check_1:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #180 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #180 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                d = _coconut_sentinel  #180 (line in Coconut source)
                x = _coconut_sentinel  #180 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #180 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #180 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_30  #180 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #180 (line in Coconut source)
                    d = _coconut_match_set_name_d  #180 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #180 (line in Coconut source)
                    x = _coconut_match_set_name_x  #180 (line in Coconut source)

            if _coconut_match_check_1:  #180 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 10, type(x).__name__ + "".join((" " + showPrec(11, f) for f in tuple.__iter__(x))))  #180 (line in Coconut source)



        if _coconut_match_check_1 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_data:', _coconut_match_args)  #174 (line in Coconut source)




if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def _show_polymorphic(d: int, x: Polymorphic) -> str:  #183 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_mark_as_match  #184 (line in Coconut source)
    def _show_polymorphic(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #183 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #183 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #183 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #183 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #183 (line in Coconut source)
        if not _coconut_match_check_2:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #185 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                d = _coconut_sentinel  #185 (line in Coconut source)
                val = _coconut_sentinel  #185 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("d" not in _coconut_match_kwargs):  #185 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #185 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #185 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_32  #185 (line in Coconut source)
                _coconut_match_temp_34 = Pure  #185 (line in Coconut source)
                _coconut_match_temp_35 = _coconut.getattr(_coconut_match_temp_34, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_34)  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_2 = True  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                _coconut_match_check_2 = False  #185 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #185 (line in Coconut source)
                    _coconut_match_set_name_val = _coconut_sentinel  #185 (line in Coconut source)
                    if (_coconut_match_temp_35) and (_coconut.isinstance(_coconut_match_temp_33, Pure)):  #185 (line in Coconut source)
                        if TYPE_CHECKING:  #185 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_33  #185 (line in Coconut source)
                        else:  #185 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_tuple_getitem(_coconut_match_temp_33, _coconut_all_fields)  #185 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_36) >= 1:  #185 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_match_temp_36[0]  #185 (line in Coconut source)
                            _coconut_match_temp_37 = (_coconut.len(_coconut_match_temp_36) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_36) <= _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_33, "_coconut_data_defaults", {}) and _coconut_match_temp_36[i] == _coconut.getattr(_coconut_match_temp_33, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_33, "__match_args__") else _coconut.len(_coconut_match_temp_36) == 1  #185 (line in Coconut source)
                            if _coconut_match_temp_37:  #185 (line in Coconut source)
                                _coconut_match_check_2 = True  #185 (line in Coconut source)
                    if _coconut_match_check_2:  #185 (line in Coconut source)
                        if _coconut_match_set_name_val is not _coconut_sentinel:  #185 (line in Coconut source)
                            val = _coconut_match_set_name_val  #185 (line in Coconut source)

                if not _coconut_match_check_2:  #185 (line in Coconut source)
                    if (not _coconut_match_temp_35) and (_coconut.isinstance(_coconut_match_temp_33, Pure)):  #185 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_self_match(Pure, _coconut_match_temp_33)  # type: _coconut.bool  #185 (line in Coconut source)
                        _coconut_match_check_2 = True  #185 (line in Coconut source)
                    if _coconut_match_check_2:  #185 (line in Coconut source)
                        _coconut_match_check_2 = False  #185 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #185 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_sentinel  #185 (line in Coconut source)
                            if _coconut_match_temp_38:  #185 (line in Coconut source)
                                _coconut_match_set_name_val = _coconut_match_temp_33  #185 (line in Coconut source)
                                _coconut_match_check_2 = True  #185 (line in Coconut source)
                            if _coconut_match_check_2:  #185 (line in Coconut source)
                                if _coconut_match_set_name_val is not _coconut_sentinel:  #185 (line in Coconut source)
                                    val = _coconut_match_set_name_val  #185 (line in Coconut source)

                        if not _coconut_match_check_2:  #185 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_sentinel  #185 (line in Coconut source)
                            if not _coconut_match_temp_38:  #185 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #185 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_39, _coconut.tuple):  #185 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #185 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_39) < 1:  #185 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_39),))  #185 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut.getattr(_coconut_match_temp_33, _coconut_match_temp_39[0], _coconut_sentinel)  #185 (line in Coconut source)
                                if _coconut_match_temp_40 is not _coconut_sentinel:  #185 (line in Coconut source)
                                    _coconut_match_set_name_val = _coconut_match_temp_40  #185 (line in Coconut source)
                                    _coconut_match_check_2 = True  #185 (line in Coconut source)
                            if _coconut_match_check_2:  #185 (line in Coconut source)
                                if _coconut_match_set_name_val is not _coconut_sentinel:  #185 (line in Coconut source)
                                    val = _coconut_match_set_name_val  #185 (line in Coconut source)




            if _coconut_match_check_2:  #185 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #185 (line in Coconut source)
                    d = _coconut_match_set_name_d  #185 (line in Coconut source)

            if _coconut_match_check_2:  #185 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 10, "pure " + showPrec(11, val))  #185 (line in Coconut source)

        if not _coconut_match_check_2:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #186 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                d = _coconut_sentinel  #186 (line in Coconut source)
                msg = _coconut_sentinel  #186 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("d" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #186 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #186 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_41  #186 (line in Coconut source)
                _coconut_match_temp_43 = Fail  #186 (line in Coconut source)
                _coconut_match_temp_44 = _coconut.getattr(_coconut_match_temp_43, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_43)  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                _coconut_match_check_2 = False  #186 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #186 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_sentinel  #186 (line in Coconut source)
                    if (_coconut_match_temp_44) and (_coconut.isinstance(_coconut_match_temp_42, Fail)):  #186 (line in Coconut source)
                        if TYPE_CHECKING:  #186 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_match_temp_42  #186 (line in Coconut source)
                        else:  #186 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_tuple_getitem(_coconut_match_temp_42, _coconut_all_fields)  #186 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_45) >= 1:  #186 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_45[0]  #186 (line in Coconut source)
                            _coconut_match_temp_46 = (_coconut.len(_coconut_match_temp_45) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_42, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_45) <= _coconut.len(_coconut.getattr(_coconut_match_temp_42, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_42, "_coconut_data_defaults", {}) and _coconut_match_temp_45[i] == _coconut.getattr(_coconut_match_temp_42, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_42, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_42, "__match_args__") else _coconut.len(_coconut_match_temp_45) == 1  #186 (line in Coconut source)
                            if _coconut_match_temp_46:  #186 (line in Coconut source)
                                _coconut_match_check_2 = True  #186 (line in Coconut source)
                    if _coconut_match_check_2:  #186 (line in Coconut source)
                        if _coconut_match_set_name_msg is not _coconut_sentinel:  #186 (line in Coconut source)
                            msg = _coconut_match_set_name_msg  #186 (line in Coconut source)

                if not _coconut_match_check_2:  #186 (line in Coconut source)
                    if (not _coconut_match_temp_44) and (_coconut.isinstance(_coconut_match_temp_42, Fail)):  #186 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_self_match(Fail, _coconut_match_temp_42)  # type: _coconut.bool  #186 (line in Coconut source)
                        _coconut_match_check_2 = True  #186 (line in Coconut source)
                    if _coconut_match_check_2:  #186 (line in Coconut source)
                        _coconut_match_check_2 = False  #186 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #186 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_sentinel  #186 (line in Coconut source)
                            if _coconut_match_temp_47:  #186 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_match_temp_42  #186 (line in Coconut source)
                                _coconut_match_check_2 = True  #186 (line in Coconut source)
                            if _coconut_match_check_2:  #186 (line in Coconut source)
                                if _coconut_match_set_name_msg is not _coconut_sentinel:  #186 (line in Coconut source)
                                    msg = _coconut_match_set_name_msg  #186 (line in Coconut source)

                        if not _coconut_match_check_2:  #186 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_sentinel  #186 (line in Coconut source)
                            if not _coconut_match_temp_47:  #186 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut.getattr(Fail, '__match_args__', ())  # type: _coconut.typing.Any  #186 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple):  #186 (line in Coconut source)
                                    raise _coconut.TypeError("Fail.__match_args__ must be a tuple")  #186 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_48) < 1:  #186 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Fail' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #186 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_42, _coconut_match_temp_48[0], _coconut_sentinel)  #186 (line in Coconut source)
                                if _coconut_match_temp_49 is not _coconut_sentinel:  #186 (line in Coconut source)
                                    _coconut_match_set_name_msg = _coconut_match_temp_49  #186 (line in Coconut source)
                                    _coconut_match_check_2 = True  #186 (line in Coconut source)
                            if _coconut_match_check_2:  #186 (line in Coconut source)
                                if _coconut_match_set_name_msg is not _coconut_sentinel:  #186 (line in Coconut source)
                                    msg = _coconut_match_set_name_msg  #186 (line in Coconut source)




            if _coconut_match_check_2:  #186 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #186 (line in Coconut source)
                    d = _coconut_match_set_name_d  #186 (line in Coconut source)

            if _coconut_match_check_2:  #186 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 10, "fail " + showPrec(11, msg))  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #187 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #187 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #187 (line in Coconut source)
                _coconut_match_temp_51 = Mempty  #187 (line in Coconut source)
                _coconut_match_temp_52 = _coconut.getattr(_coconut_match_temp_51, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_51)  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                _coconut_match_check_2 = False  #187 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #187 (line in Coconut source)
                    if (_coconut_match_temp_52) and (_coconut.isinstance(_coconut_match_temp_50, Mempty)):  #187 (line in Coconut source)
                        _coconut_match_temp_53 = (_coconut_tuple_len(_coconut_match_temp_50) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_50, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_50) <= _coconut.len(_coconut.getattr(_coconut_match_temp_50, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_50, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_50, i) == _coconut.getattr(_coconut_match_temp_50, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_50, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_50, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_50) == 0  #187 (line in Coconut source)
                        if _coconut_match_temp_53:  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)

                if not _coconut_match_check_2:  #187 (line in Coconut source)
                    if (not _coconut_match_temp_52) and (_coconut.isinstance(_coconut_match_temp_50, Mempty)):  #187 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_self_match(Mempty, _coconut_match_temp_50)  # type: _coconut.bool  #187 (line in Coconut source)
                        _coconut_match_check_2 = True  #187 (line in Coconut source)
                    if _coconut_match_check_2:  #187 (line in Coconut source)
                        _coconut_match_check_2 = False  #187 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #187 (line in Coconut source)
                            if _coconut_match_temp_54:  #187 (line in Coconut source)
                                _coconut_match_check_2 = True  #187 (line in Coconut source)

                        if not _coconut_match_check_2:  #187 (line in Coconut source)
                            if not _coconut_match_temp_54:  #187 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut.getattr(Mempty, '__match_args__', ())  # type: _coconut.typing.Any  #187 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_55, _coconut.tuple):  #187 (line in Coconut source)
                                    raise _coconut.TypeError("Mempty.__match_args__ must be a tuple")  #187 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_55) < 0:  #187 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Mempty' only supports %s)" % (_coconut.len(_coconut_match_temp_55),))  #187 (line in Coconut source)
                                _coconut_match_check_2 = True  #187 (line in Coconut source)





            if _coconut_match_check_2:  #187 (line in Coconut source)

                    return "mempty"  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #188 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #188 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #188 (line in Coconut source)
                _coconut_match_temp_57 = Empty  #188 (line in Coconut source)
                _coconut_match_temp_58 = _coconut.getattr(_coconut_match_temp_57, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_57)  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_2 = True  #188 (line in Coconut source)
            if _coconut_match_check_2:  #188 (line in Coconut source)
                _coconut_match_check_2 = False  #188 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #188 (line in Coconut source)
                    if (_coconut_match_temp_58) and (_coconut.isinstance(_coconut_match_temp_56, Empty)):  #188 (line in Coconut source)
                        _coconut_match_temp_59 = (_coconut_tuple_len(_coconut_match_temp_56) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_56, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_56) <= _coconut.len(_coconut.getattr(_coconut_match_temp_56, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_56, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_56, i) == _coconut.getattr(_coconut_match_temp_56, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_56, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_56, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_56) == 0  #188 (line in Coconut source)
                        if _coconut_match_temp_59:  #188 (line in Coconut source)
                            _coconut_match_check_2 = True  #188 (line in Coconut source)

                if not _coconut_match_check_2:  #188 (line in Coconut source)
                    if (not _coconut_match_temp_58) and (_coconut.isinstance(_coconut_match_temp_56, Empty)):  #188 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_self_match(Empty, _coconut_match_temp_56)  # type: _coconut.bool  #188 (line in Coconut source)
                        _coconut_match_check_2 = True  #188 (line in Coconut source)
                    if _coconut_match_check_2:  #188 (line in Coconut source)
                        _coconut_match_check_2 = False  #188 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #188 (line in Coconut source)
                            if _coconut_match_temp_60:  #188 (line in Coconut source)
                                _coconut_match_check_2 = True  #188 (line in Coconut source)

                        if not _coconut_match_check_2:  #188 (line in Coconut source)
                            if not _coconut_match_temp_60:  #188 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut.getattr(Empty, '__match_args__', ())  # type: _coconut.typing.Any  #188 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_61, _coconut.tuple):  #188 (line in Coconut source)
                                    raise _coconut.TypeError("Empty.__match_args__ must be a tuple")  #188 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_61) < 0:  #188 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_61),))  #188 (line in Coconut source)
                                _coconut_match_check_2 = True  #188 (line in Coconut source)





            if _coconut_match_check_2:  #188 (line in Coconut source)

                    return "empty"  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #189 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                x = _coconut_sentinel  #189 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_62  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #189 (line in Coconut source)
                    x = _coconut_match_set_name_x  #189 (line in Coconut source)

            if _coconut_match_check_2:  #189 (line in Coconut source)

                    return repr(x)  #189 (line in Coconut source)



        if _coconut_match_check_2 is False:  #183 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_polymorphic:', _coconut_match_args)  #183 (line in Coconut source)




def showsPrec(d: int, x: T.Any) -> ShowS:  #192 (line in Coconut source)
    """
    showsPrec :: Show a => Int -> a -> ShowS
    -- d is the operator precedence of the enclosing context (0-11), which
    --  decides whether x needs parentheses (function application is 10)
    """  #197 (line in Coconut source)
    return lambda s: showPrec(d, x) + s  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec)  #192 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def show(x: T.Any) -> str:  #201 (line in Coconut source)
    """
    show :: Show a => a -> String
    -- show gives Haskell syntax, e.g. show(Just([1, 2])) == "Just [1,2]"
    --  (see repr for Python syntax)
    """  #206 (line in Coconut source)
    return _coconut_tail_call(showPrec, 0, x)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #201 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def shows(x: T.Any) -> ShowS:  #210 (line in Coconut source)
    """
    shows :: Show a => a -> ShowS
    """  #213 (line in Coconut source)
    return _coconut_tail_call(showsPrec, 0, x)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows)  #210 (line in Coconut source)


if TYPE_CHECKING:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def showList(xs: _coconut.typing.Iterable[T.Any]) -> ShowS:  #217 (line in Coconut source)
        """
    showList :: Show a => [a] -> ShowS
    -- a list of Chars (a str) is shown as a string, as in Haskell
    """  #217 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #217 (line in Coconut source)
else:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    @_coconut_mark_as_match  #221 (line in Coconut source)
    def showList(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)
        """
    showList :: Show a => [a] -> ShowS
    -- a list of Chars (a str) is shown as a string, as in Haskell
    """  #217 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #217 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #217 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #217 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #217 (line in Coconut source)
        if not _coconut_match_check_3:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #223 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                xs = _coconut_sentinel  #223 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("xs" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("xs")  #223 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_63, str):  #223 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_63  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_3 = True  #223 (line in Coconut source)
            if _coconut_match_check_3:  #223 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #223 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #223 (line in Coconut source)

            if _coconut_match_check_3:  #223 (line in Coconut source)

                    return _coconut_tail_call(shows, xs)  #223 (line in Coconut source)

        if not _coconut_match_check_3:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #224 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                xs = _coconut_sentinel  #224 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("xs" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("xs")  #224 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_64  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_3 = True  #224 (line in Coconut source)
            if _coconut_match_check_3:  #224 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #224 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #224 (line in Coconut source)

            if _coconut_match_check_3:  #224 (line in Coconut source)

                    return lambda s: _show_items(xs, "[", "]") + s  #224 (line in Coconut source)



        if _coconut_match_check_3 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showList:', _coconut_match_args)  #217 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #227 (line in Coconut source)

def showListWith(showx: _coconut.typing.Callable[[_coconut_typevar_A_0], ShowS], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> ShowS:  #227 (line in Coconut source)
    """
    import Text.Show
    showListWith :: (a -> ShowS) -> [a] -> ShowS
    """  #231 (line in Coconut source)
    return lambda s: "[" + ",".join((showx(x)("") for x in xs)) + "]" + s  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showListWith)  #227 (line in Coconut source)


def showString(x: str) -> ShowS:  #235 (line in Coconut source)
    """
    showString :: String -> ShowS
    """  #238 (line in Coconut source)
    return lambda s: x + s  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showString)  #235 (line in Coconut source)


def showChar(c: str) -> ShowS:  #242 (line in Coconut source)
    """
    showChar :: Char -> ShowS
    """  #245 (line in Coconut source)
    return lambda s: c + s  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showChar)  #242 (line in Coconut source)


def showParen(parens: bool, showFunc: ShowS) -> ShowS:  #249 (line in Coconut source)
    """
    showParen :: Bool -> ShowS -> ShowS
    """  #252 (line in Coconut source)
    return lambda s: "(" + showFunc(")" + s) if parens else showFunc(s)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showParen)  #249 (line in Coconut source)


def showSpace(s: str) -> str:  #256 (line in Coconut source)
    """
    import GHC.Show
    showSpace :: ShowS
    """  #260 (line in Coconut source)
    return " " + s  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSpace)  #256 (line in Coconut source)


__all__ = ["Show", "ShowS", "showLitString", "showLitChar", "showFloat", "showPrec", "showsPrec", "show", "shows", "showList", "showListWith", "showString", "showChar", "showParen", "showSpace"]  #264 (line in Coconut source)
