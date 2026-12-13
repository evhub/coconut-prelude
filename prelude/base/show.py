#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f90aeae

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from show.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Show type class: converting values to Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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
    --  applications (e.g. show(Just(-1)) == "Just (-1)"), and Python's
    --  built-in types are shown in Haskell syntax (e.g. lists as
    --  "[1,2,3]", strs as Haskell string literals, None as "()", dicts as
    --  "fromList [(k,v)]", Fractions as "n % d", and complex numbers as
    --  "re :+ im")
    """  #31 (line in Coconut source)


#: type ShowS = String -> String
if TYPE_CHECKING:  #35 (line in Coconut source)
    ShowS: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str], str]'  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    ShowS = _coconut_type_alias('ShowS', '_coconut.typing.Callable[[str], str]', _coconut.globals())  #35 (line in Coconut source)



# Literals:

_char_escapes: T.Dict[str, str] = {"\\": "\\\\", "\n": "\\n", "\t": "\\t", "\r": "\\r", "\a": "\\a", "\b": "\\b", "\f": "\\f", "\v": "\\v", "\x00": "\\NUL", "\x7f": "\\DEL"}  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

_ascii_names: T.Tuple[str, ...] = ("NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT", "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB", "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


def _escape_char(c: str) -> str:  #60 (line in Coconut source)
    if c in _char_escapes:  #61 (line in Coconut source)
        return _char_escapes[c]  #62 (line in Coconut source)
    n = ord(c)  #63 (line in Coconut source)
    if n < 32:  #64 (line in Coconut source)
        return "\\" + _ascii_names[n]  #65 (line in Coconut source)
    if n > 126:  #66 (line in Coconut source)
        return "\\" + str(n)  #67 (line in Coconut source)
    return c  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape_char)  #70 (line in Coconut source)

def showLitString(s: str) -> str:  #71 (line in Coconut source)
    """
    The Haskell string literal for s, e.g. showLitString('a"b') == '"a\\"b"'.
    """  #74 (line in Coconut source)

    def go(acc: T.Tuple[str, ...], ic: (_coconut.typing.Tuple[int, str])) -> T.Tuple[str, ...]:  #76 (line in Coconut source)
        i, c = ic  #77 (line in Coconut source)
        escaped = '\\"' if c == '"' else _escape_char(c)  #78 (line in Coconut source)
# a numeric escape followed by a digit needs a \& separator, as does \SO followed by H
        needs_sep = (i > 0 and ((_escape_char(s[i - 1]).lstrip("\\").isdigit() and c.isdigit()) or (s[i - 1] == "\x0e" and c == "H")))  #80 (line in Coconut source)
        return acc + (("\\&" if needs_sep else "") + escaped,)  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int})  #86 (line in Coconut source)

    return '"' + "".join(reduce(go, enumerate(s), ())) + '"'  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitString)  #89 (line in Coconut source)

def showLitChar(c: str) -> str:  #90 (line in Coconut source)
    """
    The Haskell character literal for c, e.g. showLitChar("'") == "'\\\\''".
    """  #93 (line in Coconut source)
    return "'" + ("\\'" if c == "'" else _escape_char(c)) + "'"  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitChar)  #96 (line in Coconut source)

def showFloat(x: float) -> str:  #97 (line in Coconut source)
    """
    Show a float as Haskell does: in fixed notation for 0.1 <= |x| < 10^7,
    and in scientific notation otherwise (e.g. "1.0e-2", "1.0e7").
    """  #101 (line in Coconut source)
    if x != x:  #102 (line in Coconut source)
        return "NaN"  #103 (line in Coconut source)
    if x in (float("inf"), float("-inf")):  #104 (line in Coconut source)
        return "Infinity" if x > 0 else "-Infinity"  #105 (line in Coconut source)
    if x == 0:  #106 (line in Coconut source)
        return "-0.0" if str(x).startswith("-") else "0.0"  #107 (line in Coconut source)
    sign = "-" if x < 0 else ""  #108 (line in Coconut source)
    digits_tuple = _Decimal(repr(abs(x))).normalize().as_tuple()  #109 (line in Coconut source)
    digits = "".join((str(d) for d in digits_tuple.digits))  #110 (line in Coconut source)
    exp10 = len(digits) + T.cast(int, digits_tuple.exponent)  # x = 0.digits * 10^exp10  #111 (line in Coconut source)
    if 0 <= exp10 <= 7:  #112 (line in Coconut source)
        int_part = digits[:exp10].ljust(exp10, "0") or "0"  #113 (line in Coconut source)
        frac_part = digits[exp10:] or "0"  #114 (line in Coconut source)
        return sign + int_part + "." + frac_part  #115 (line in Coconut source)
    return sign + digits[0] + "." + (digits[1:] or "0") + "e" + str(exp10 - 1)  #116 (line in Coconut source)


# showsPrec:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFloat)  #121 (line in Coconut source)

def _paren(cond: bool, s: str) -> str:  #122 (line in Coconut source)
    return "(" + s + ")" if cond else s  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #125 (line in Coconut source)

def _is_data(x: T.Any) -> bool:  #126 (line in Coconut source)
    return (isinstance)(x, tuple) and type(x) is not tuple and (hasattr)(x, "_fields")  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #129 (line in Coconut source)

def _show_items(items: T.Iterable[T.Any], open_: str, close: str) -> str:  #130 (line in Coconut source)
    return open_ + ",".join((showPrec(0, x) for x in items)) + close  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_items)  #133 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def showPrec(d: int, x: T.Any) -> str:  #134 (line in Coconut source)
    """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #137 (line in Coconut source)
    if (hasattr)(x, "__showsPrec__"):  #138 (line in Coconut source)
        return _coconut_tail_call(x.__showsPrec__(d), "")  #139 (line in Coconut source)
    if (hasattr)(x, "__show__"):  #140 (line in Coconut source)
        return _coconut_tail_call(x.__show__)  #141 (line in Coconut source)
    if (isinstance)(x, Polymorphic):  #142 (line in Coconut source)
        return _coconut_tail_call(_show_polymorphic, d, x)  #143 (line in Coconut source)
    if x is None:  #144 (line in Coconut source)
        return "()"  #145 (line in Coconut source)
    if (isinstance)(x, bool):  #146 (line in Coconut source)
        return "True" if x else "False"  #147 (line in Coconut source)
    if (isinstance)(x, int):  #148 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 6 and x < 0, str(x))  #149 (line in Coconut source)
    if (isinstance)(x, float):  #150 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 6 and (x < 0 or str(x).startswith("-")), showFloat(x))  #151 (line in Coconut source)
    if (isinstance)(x, _Fraction):  #152 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 7, showPrec(8, x.numerator) + " % " + showPrec(8, x.denominator))  #153 (line in Coconut source)
    if (isinstance)(x, complex):  #154 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 6, showPrec(7, x.real) + " :+ " + showPrec(7, x.imag))  #155 (line in Coconut source)
    if (isinstance)(x, str):  #156 (line in Coconut source)
        return _coconut_tail_call(showLitString, x)  #157 (line in Coconut source)
    if _is_data(x):  #158 (line in Coconut source)
        return _coconut_tail_call(_show_data, d, x)  #159 (line in Coconut source)
    if (isinstance)(x, tuple):  #160 (line in Coconut source)
        return _show_items(x, "(", ")") if len(x) != 1 else "Solo " + showPrec(11, x[0])  #161 (line in Coconut source)
    if (isinstance)(x, _Mapping):  #162 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 10, "fromList " + _show_items(x.items(), "[", "]"))  #163 (line in Coconut source)
    if (isinstance)(x, _Set):  #164 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 10, "fromList " + _show_items(sorted(x, key=repr), "[", "]"))  #165 (line in Coconut source)
    if (isinstance)(x, (bytes, bytearray)):  #166 (line in Coconut source)
        return _coconut_tail_call(showLitString, x.decode("latin-1"))  #167 (line in Coconut source)
    if (isinstance)(x, _Iterable):  #168 (line in Coconut source)
        return _coconut_tail_call(_show_items, x, "[", "]")  #169 (line in Coconut source)
    return _coconut_tail_call(repr, x)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPrec)  #172 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def _show_data(d: int, x: T.Any) -> str:  #173 (line in Coconut source)
    name = type(x).__name__  #174 (line in Coconut source)
    fields = (tuple)(tuple.__iter__(x))  #175 (line in Coconut source)
    if not fields:  #176 (line in Coconut source)
        return name  #177 (line in Coconut source)
    return _coconut_tail_call(_paren, d > 10, name + "".join((" " + showPrec(11, f) for f in fields)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_data)  #180 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def _show_polymorphic(d: int, x: Polymorphic) -> str:  #181 (line in Coconut source)
    _coconut_case_match_to_0 = x  #181 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        val = _coconut_sentinel  #182 (line in Coconut source)
    _coconut_match_temp_1 = Pure  #182 (line in Coconut source)
    _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #182 (line in Coconut source)
    _coconut_case_match_check_0 = True  #182 (line in Coconut source)
    if _coconut_case_match_check_0:  #182 (line in Coconut source)
        _coconut_case_match_check_0 = False  #182 (line in Coconut source)
        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_match_set_name_val = _coconut_sentinel  #182 (line in Coconut source)
            if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, Pure)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #182 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_case_match_to_0[0]  #182 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #182 (line in Coconut source)
                if _coconut_match_temp_2:  #182 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_case_match_check_0:  #182 (line in Coconut source)
                if _coconut_match_set_name_val is not _coconut_sentinel:  #182 (line in Coconut source)
                    val = _coconut_match_set_name_val  #182 (line in Coconut source)

        if not _coconut_case_match_check_0:  #182 (line in Coconut source)
            if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, Pure)):  #182 (line in Coconut source)
                _coconut_case_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_case_match_check_0:  #182 (line in Coconut source)
                _coconut_case_match_check_0 = False  #182 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_match_set_name_val = _coconut_sentinel  #182 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #182 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_case_match_to_0  #182 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #182 (line in Coconut source)
                    if _coconut_case_match_check_0:  #182 (line in Coconut source)
                        if _coconut_match_set_name_val is not _coconut_sentinel:  #182 (line in Coconut source)
                            val = _coconut_match_set_name_val  #182 (line in Coconut source)

                if not _coconut_case_match_check_0:  #182 (line in Coconut source)
                    _coconut_match_set_name_val = _coconut_sentinel  #182 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #182 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #182 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #182 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #182 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) < 1:  #182 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #182 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #182 (line in Coconut source)
                        if _coconut_match_temp_4 is not _coconut_sentinel:  #182 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_match_temp_4  #182 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #182 (line in Coconut source)
                    if _coconut_case_match_check_0:  #182 (line in Coconut source)
                        if _coconut_match_set_name_val is not _coconut_sentinel:  #182 (line in Coconut source)
                            val = _coconut_match_set_name_val  #182 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #182 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 10, "pure " + showPrec(11, val))  #182 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            msg = _coconut_sentinel  #183 (line in Coconut source)
        _coconut_match_temp_6 = Fail  #183 (line in Coconut source)
        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_6, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_6)  #183 (line in Coconut source)
        _coconut_case_match_check_0 = True  #183 (line in Coconut source)
        if _coconut_case_match_check_0:  #183 (line in Coconut source)
            _coconut_case_match_check_0 = False  #183 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #183 (line in Coconut source)
                if (_coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, Fail)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #183 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_case_match_to_0[0]  #183 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #183 (line in Coconut source)
                    if _coconut_match_temp_7:  #183 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #183 (line in Coconut source)
                if _coconut_case_match_check_0:  #183 (line in Coconut source)
                    if _coconut_match_set_name_msg is not _coconut_sentinel:  #183 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #183 (line in Coconut source)

            if not _coconut_case_match_check_0:  #183 (line in Coconut source)
                if (not _coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, Fail)):  #183 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #183 (line in Coconut source)
                if _coconut_case_match_check_0:  #183 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #183 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #183 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_sentinel  #183 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #183 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_case_match_to_0  #183 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #183 (line in Coconut source)
                        if _coconut_case_match_check_0:  #183 (line in Coconut source)
                            if _coconut_match_set_name_msg is not _coconut_sentinel:  #183 (line in Coconut source)
                                msg = _coconut_match_set_name_msg  #183 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #183 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_sentinel  #183 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #183 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(Fail, '__match_args__', ())  # type: _coconut.typing.Any  #183 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #183 (line in Coconut source)
                                raise _coconut.TypeError("Fail.__match_args__ must be a tuple")  #183 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_8) < 1:  #183 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Fail' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #183 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_8[0], _coconut_sentinel)  #183 (line in Coconut source)
                            if _coconut_match_temp_9 is not _coconut_sentinel:  #183 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_match_temp_9  #183 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #183 (line in Coconut source)
                        if _coconut_case_match_check_0:  #183 (line in Coconut source)
                            if _coconut_match_set_name_msg is not _coconut_sentinel:  #183 (line in Coconut source)
                                msg = _coconut_match_set_name_msg  #183 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
            return _coconut_tail_call(_paren, d > 10, "fail " + showPrec(11, msg))  #183 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #184 (line in Coconut source)
        _coconut_match_temp_11 = Mempty  #184 (line in Coconut source)
        _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #184 (line in Coconut source)
        _coconut_case_match_check_0 = True  #184 (line in Coconut source)
        if _coconut_case_match_check_0:  #184 (line in Coconut source)
            _coconut_case_match_check_0 = False  #184 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #184 (line in Coconut source)
                if (_coconut_match_temp_10) and (_coconut.isinstance(_coconut_case_match_to_0, Mempty)):  #184 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 0  #184 (line in Coconut source)
                    if _coconut_match_temp_12:  #184 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #184 (line in Coconut source)

            if not _coconut_case_match_check_0:  #184 (line in Coconut source)
                if (not _coconut_match_temp_10) and (_coconut.isinstance(_coconut_case_match_to_0, Mempty)):  #184 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #184 (line in Coconut source)
                if _coconut_case_match_check_0:  #184 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #184 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #184 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #184 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #184 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #184 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #184 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(Mempty, '__match_args__', ())  # type: _coconut.typing.Any  #184 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #184 (line in Coconut source)
                                raise _coconut.TypeError("Mempty.__match_args__ must be a tuple")  #184 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_13) < 0:  #184 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Mempty' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #184 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #184 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #184 (line in Coconut source)
            return "mempty"  #184 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
        _coconut_match_temp_15 = Empty  #185 (line in Coconut source)
        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #185 (line in Coconut source)
        _coconut_case_match_check_0 = True  #185 (line in Coconut source)
        if _coconut_case_match_check_0:  #185 (line in Coconut source)
            _coconut_case_match_check_0 = False  #185 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #185 (line in Coconut source)
                if (_coconut_match_temp_14) and (_coconut.isinstance(_coconut_case_match_to_0, Empty)):  #185 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 0  #185 (line in Coconut source)
                    if _coconut_match_temp_16:  #185 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #185 (line in Coconut source)

            if not _coconut_case_match_check_0:  #185 (line in Coconut source)
                if (not _coconut_match_temp_14) and (_coconut.isinstance(_coconut_case_match_to_0, Empty)):  #185 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #185 (line in Coconut source)
                if _coconut_case_match_check_0:  #185 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #185 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #185 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #185 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #185 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #185 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #185 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut.getattr(Empty, '__match_args__', ())  # type: _coconut.typing.Any  #185 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_17, _coconut.tuple):  #185 (line in Coconut source)
                                raise _coconut.TypeError("Empty.__match_args__ must be a tuple")  #185 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_17) < 0:  #185 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_17),))  #185 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #185 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #185 (line in Coconut source)
            return "empty"  #185 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #186 (line in Coconut source)
        _coconut_case_match_check_0 = True  #186 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #186 (line in Coconut source)
            return _coconut_tail_call(repr, x)  #186 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut.match_already_handled()  #181 (line in Coconut source)

    raise _coconut_MatchError('def _show_polymorphic(d: int, x: Polymorphic) -> str = match x:', _coconut_case_match_to_0)  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_polymorphic)  #188 (line in Coconut source)

def showsPrec(d: int, x: T.Any) -> ShowS:  #189 (line in Coconut source)
    """
    showsPrec :: Show a => Int -> a -> ShowS
    -- d is the operator precedence of the enclosing context (0-11), which
    --  decides whether x needs parentheses (function application is 10)
    """  #194 (line in Coconut source)
    return lambda s: showPrec(d, x) + s  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec)  #197 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def show(x: T.Any) -> str:  #198 (line in Coconut source)
    """
    show :: Show a => a -> String
    -- show gives Haskell syntax, e.g. show(Just([1, 2])) == "Just [1,2]"
    --  (see repr for Python syntax)
    """  #203 (line in Coconut source)
    return _coconut_tail_call(showPrec, 0, x)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #206 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def shows(x: T.Any) -> ShowS:  #207 (line in Coconut source)
    """
    shows :: Show a => a -> ShowS
    """  #210 (line in Coconut source)
    return _coconut_tail_call(showsPrec, 0, x)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows)  #213 (line in Coconut source)

def showList(xs: T.Iterable[T.Any]) -> ShowS:  #214 (line in Coconut source)
    """
    showList :: Show a => [a] -> ShowS
    """  #217 (line in Coconut source)
    return lambda s: _show_items(xs, "[", "]") + s  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showList)  #220 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #221 (line in Coconut source)

def showListWith(showx: _coconut.typing.Callable[[_coconut_typevar_A_0], ShowS], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> ShowS:  #221 (line in Coconut source)
    """
    import Text.Show
    showListWith :: (a -> ShowS) -> [a] -> ShowS
    """  #225 (line in Coconut source)
    return lambda s: "[" + ",".join((showx(x)("") for x in xs)) + "]" + s  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showListWith)  #228 (line in Coconut source)

def showString(x: str) -> ShowS:  #229 (line in Coconut source)
    """
    showString :: String -> ShowS
    """  #232 (line in Coconut source)
    return lambda s: x + s  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showString)  #235 (line in Coconut source)

def showChar(c: str) -> ShowS:  #236 (line in Coconut source)
    """
    showChar :: Char -> ShowS
    """  #239 (line in Coconut source)
    return lambda s: c + s  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showChar)  #242 (line in Coconut source)

def showParen(parens: bool, showFunc: ShowS) -> ShowS:  #243 (line in Coconut source)
    """
    showParen :: Bool -> ShowS -> ShowS
    """  #246 (line in Coconut source)
    return lambda s: "(" + showFunc(")" + s) if parens else showFunc(s)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showParen)  #249 (line in Coconut source)

def showSpace(s: str) -> str:  #250 (line in Coconut source)
    """
    import GHC.Show
    showSpace :: ShowS
    """  #254 (line in Coconut source)
    return " " + s  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSpace)  #257 (line in Coconut source)

__all__ = ["Show", "ShowS", "showLitString", "showLitChar", "showFloat", "showPrec", "showsPrec", "show", "shows", "showList", "showListWith", "showString", "showChar", "showParen", "showSpace"]  #258 (line in Coconut source)
