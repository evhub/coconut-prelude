#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2036b5af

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


@_coconut_tco  #144 (line in Coconut source)
def showPrec(d: int, x: T.Any) -> str:  #144 (line in Coconut source)
    """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #147 (line in Coconut source)
    if (hasattr)(x, "__showsPrec__"):  #148 (line in Coconut source)
        return _coconut_tail_call(x.__showsPrec__(d), "")  #149 (line in Coconut source)
    if (hasattr)(x, "__show__"):  #150 (line in Coconut source)
        return _coconut_tail_call(x.__show__)  #151 (line in Coconut source)
    if (isinstance)(x, Polymorphic):  #152 (line in Coconut source)
        return _coconut_tail_call(_show_polymorphic, d, x)  #153 (line in Coconut source)
    if x is None:  #154 (line in Coconut source)
        return "()"  #155 (line in Coconut source)
    if (isinstance)(x, bool):  #156 (line in Coconut source)
        return "True" if x else "False"  #157 (line in Coconut source)
    if (isinstance)(x, int):  #158 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 6 and x < 0, str(x))  #159 (line in Coconut source)
    if (isinstance)(x, float):  #160 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 6 and (x < 0 or str(x).startswith("-")), showFloat(x))  #161 (line in Coconut source)
    if (isinstance)(x, _Fraction):  #162 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 7, showPrec(8, x.numerator) + " % " + showPrec(8, x.denominator))  #163 (line in Coconut source)
    if (isinstance)(x, complex):  #164 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 6, showPrec(7, x.real) + " :+ " + showPrec(7, x.imag))  #165 (line in Coconut source)
    if (isinstance)(x, str):  #166 (line in Coconut source)
        return _coconut_tail_call(showLitString, x)  #167 (line in Coconut source)
    if _is_data(x):  #168 (line in Coconut source)
        return _coconut_tail_call(_show_data, d, x)  #169 (line in Coconut source)
    if (isinstance)(x, tuple):  #170 (line in Coconut source)
        if len(x) != 1:  #171 (line in Coconut source)
            return _coconut_tail_call(_show_items, x, "(", ")")  #171 (line in Coconut source)
        return "Solo " + showPrec(11, x[0])  #171 (line in Coconut source)
    if (isinstance)(x, _Mapping):  #172 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 10, "fromList " + _show_items(_sorted_if_possible(x.items(), _coconut.operator.itemgetter((0))), "[", "]"))  #173 (line in Coconut source)
    if (isinstance)(x, _Set):  #174 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 10, "fromList " + _show_items(_sorted_if_possible(x, ident), "[", "]"))  #175 (line in Coconut source)
    if (isinstance)(x, (bytes, bytearray)):  #176 (line in Coconut source)
        return _coconut_tail_call(showLitString, x.decode("latin-1"))  #177 (line in Coconut source)
    if (isinstance)(x, _Iterable):  #178 (line in Coconut source)
        return _coconut_tail_call(_show_items, x, "[", "]")  #179 (line in Coconut source)
    if (isinstance)(x, (OSError, EOFError)):  #180 (line in Coconut source)
        from prelude.base.ioerror import _show_ioerror  #181 (line in Coconut source)
        return _coconut_tail_call(_show_ioerror, x)  #182 (line in Coconut source)
    return repr(x)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPrec)  #144 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _show_data(d: int, x: T.Any) -> str:  #186 (line in Coconut source)
    name = type(x).__name__  #187 (line in Coconut source)
    fields = (tuple)(tuple.__iter__(x))  #188 (line in Coconut source)
    if not fields:  #189 (line in Coconut source)
        return name  #190 (line in Coconut source)
    if getattr(x, "__record_syntax__", False):  #191 (line in Coconut source)
        return _coconut_tail_call(_paren, d > 10, name + " {" + ", ".join(("{_coconut_format_0} = {_coconut_format_1}".format(_coconut_format_0=(k), _coconut_format_1=(showPrec(0, v))) for k, v in zip(x._fields, fields))) + "}")  #192 (line in Coconut source)
    return _coconut_tail_call(_paren, d > 10, name + "".join((" " + showPrec(11, f) for f in fields)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_data)  #186 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def _show_polymorphic(d: int, x: Polymorphic) -> str:  #199 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_mark_as_match  #200 (line in Coconut source)
    def _show_polymorphic(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #199 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #199 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_0:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #201 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                d = _coconut_sentinel  #201 (line in Coconut source)
                val = _coconut_sentinel  #201 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("d" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #201 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #201 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_0  #201 (line in Coconut source)
                _coconut_match_temp_2 = Pure  #201 (line in Coconut source)
                _coconut_match_temp_3 = _coconut.getattr(_coconut_match_temp_2, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_2)  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)
                _coconut_match_check_0 = False  #201 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_match_set_name_val = _coconut_sentinel  #201 (line in Coconut source)
                    if (_coconut_match_temp_3) and (_coconut.isinstance(_coconut_match_temp_1, Pure)):  #201 (line in Coconut source)
                        if TYPE_CHECKING:  #201 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_1  #201 (line in Coconut source)
                        else:  #201 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_tuple_getitem(_coconut_match_temp_1, _coconut_all_fields)  #201 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_4) >= 1:  #201 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_match_temp_4[0]  #201 (line in Coconut source)
                            _coconut_match_temp_5 = (_coconut.len(_coconut_match_temp_4) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_4) <= _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_1, "_coconut_data_defaults", {}) and _coconut_match_temp_4[i] == _coconut.getattr(_coconut_match_temp_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_1, "__match_args__") else _coconut.len(_coconut_match_temp_4) == 1  #201 (line in Coconut source)
                            if _coconut_match_temp_5:  #201 (line in Coconut source)
                                _coconut_match_check_0 = True  #201 (line in Coconut source)
                    if _coconut_match_check_0:  #201 (line in Coconut source)
                        if _coconut_match_set_name_val is not _coconut_sentinel:  #201 (line in Coconut source)
                            val = _coconut_match_set_name_val  #201 (line in Coconut source)

                if not _coconut_match_check_0:  #201 (line in Coconut source)
                    if (not _coconut_match_temp_3) and (_coconut.isinstance(_coconut_match_temp_1, Pure)):  #201 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_self_match(Pure, _coconut_match_temp_1)  # type: _coconut.bool  #201 (line in Coconut source)
                        _coconut_match_check_0 = True  #201 (line in Coconut source)
                    if _coconut_match_check_0:  #201 (line in Coconut source)
                        _coconut_match_check_0 = False  #201 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #201 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_sentinel  #201 (line in Coconut source)
                            if _coconut_match_temp_6:  #201 (line in Coconut source)
                                _coconut_match_set_name_val = _coconut_match_temp_1  #201 (line in Coconut source)
                                _coconut_match_check_0 = True  #201 (line in Coconut source)
                            if _coconut_match_check_0:  #201 (line in Coconut source)
                                if _coconut_match_set_name_val is not _coconut_sentinel:  #201 (line in Coconut source)
                                    val = _coconut_match_set_name_val  #201 (line in Coconut source)

                        if not _coconut_match_check_0:  #201 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_sentinel  #201 (line in Coconut source)
                            if not _coconut_match_temp_6:  #201 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #201 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #201 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #201 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_7) < 1:  #201 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #201 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_1, _coconut_match_temp_7[0], _coconut_sentinel)  #201 (line in Coconut source)
                                if _coconut_match_temp_8 is not _coconut_sentinel:  #201 (line in Coconut source)
                                    _coconut_match_set_name_val = _coconut_match_temp_8  #201 (line in Coconut source)
                                    _coconut_match_check_0 = True  #201 (line in Coconut source)
                            if _coconut_match_check_0:  #201 (line in Coconut source)
                                if _coconut_match_set_name_val is not _coconut_sentinel:  #201 (line in Coconut source)
                                    val = _coconut_match_set_name_val  #201 (line in Coconut source)




            if _coconut_match_check_0:  #201 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #201 (line in Coconut source)
                    d = _coconut_match_set_name_d  #201 (line in Coconut source)

            if _coconut_match_check_0:  #201 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 10, "pure " + showPrec(11, val))  #201 (line in Coconut source)

        if not _coconut_match_check_0:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #202 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                d = _coconut_sentinel  #202 (line in Coconut source)
                msg = _coconut_sentinel  #202 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("d" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #202 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #202 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_9  #202 (line in Coconut source)
                _coconut_match_temp_11 = Fail  #202 (line in Coconut source)
                _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)
                _coconut_match_check_0 = False  #202 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #202 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_sentinel  #202 (line in Coconut source)
                    if (_coconut_match_temp_12) and (_coconut.isinstance(_coconut_match_temp_10, Fail)):  #202 (line in Coconut source)
                        if TYPE_CHECKING:  #202 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_10  #202 (line in Coconut source)
                        else:  #202 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_tuple_getitem(_coconut_match_temp_10, _coconut_all_fields)  #202 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_13) >= 1:  #202 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_13[0]  #202 (line in Coconut source)
                            _coconut_match_temp_14 = (_coconut.len(_coconut_match_temp_13) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_13) <= _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_10, "_coconut_data_defaults", {}) and _coconut_match_temp_13[i] == _coconut.getattr(_coconut_match_temp_10, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_10, "__match_args__") else _coconut.len(_coconut_match_temp_13) == 1  #202 (line in Coconut source)
                            if _coconut_match_temp_14:  #202 (line in Coconut source)
                                _coconut_match_check_0 = True  #202 (line in Coconut source)
                    if _coconut_match_check_0:  #202 (line in Coconut source)
                        if _coconut_match_set_name_msg is not _coconut_sentinel:  #202 (line in Coconut source)
                            msg = _coconut_match_set_name_msg  #202 (line in Coconut source)

                if not _coconut_match_check_0:  #202 (line in Coconut source)
                    if (not _coconut_match_temp_12) and (_coconut.isinstance(_coconut_match_temp_10, Fail)):  #202 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_self_match(Fail, _coconut_match_temp_10)  # type: _coconut.bool  #202 (line in Coconut source)
                        _coconut_match_check_0 = True  #202 (line in Coconut source)
                    if _coconut_match_check_0:  #202 (line in Coconut source)
                        _coconut_match_check_0 = False  #202 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #202 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_sentinel  #202 (line in Coconut source)
                            if _coconut_match_temp_15:  #202 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_match_temp_10  #202 (line in Coconut source)
                                _coconut_match_check_0 = True  #202 (line in Coconut source)
                            if _coconut_match_check_0:  #202 (line in Coconut source)
                                if _coconut_match_set_name_msg is not _coconut_sentinel:  #202 (line in Coconut source)
                                    msg = _coconut_match_set_name_msg  #202 (line in Coconut source)

                        if not _coconut_match_check_0:  #202 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_sentinel  #202 (line in Coconut source)
                            if not _coconut_match_temp_15:  #202 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut.getattr(Fail, '__match_args__', ())  # type: _coconut.typing.Any  #202 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple):  #202 (line in Coconut source)
                                    raise _coconut.TypeError("Fail.__match_args__ must be a tuple")  #202 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_16) < 1:  #202 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Fail' only supports %s)" % (_coconut.len(_coconut_match_temp_16),))  #202 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut.getattr(_coconut_match_temp_10, _coconut_match_temp_16[0], _coconut_sentinel)  #202 (line in Coconut source)
                                if _coconut_match_temp_17 is not _coconut_sentinel:  #202 (line in Coconut source)
                                    _coconut_match_set_name_msg = _coconut_match_temp_17  #202 (line in Coconut source)
                                    _coconut_match_check_0 = True  #202 (line in Coconut source)
                            if _coconut_match_check_0:  #202 (line in Coconut source)
                                if _coconut_match_set_name_msg is not _coconut_sentinel:  #202 (line in Coconut source)
                                    msg = _coconut_match_set_name_msg  #202 (line in Coconut source)




            if _coconut_match_check_0:  #202 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #202 (line in Coconut source)
                    d = _coconut_match_set_name_d  #202 (line in Coconut source)

            if _coconut_match_check_0:  #202 (line in Coconut source)

                    return _coconut_tail_call(_paren, d > 10, "fail " + showPrec(11, msg))  #202 (line in Coconut source)

        if not _coconut_match_check_0:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #203 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #203 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #203 (line in Coconut source)
                _coconut_match_temp_19 = Mempty  #203 (line in Coconut source)
                _coconut_match_temp_20 = _coconut.getattr(_coconut_match_temp_19, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_19)  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)
                _coconut_match_check_0 = False  #203 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #203 (line in Coconut source)
                    if (_coconut_match_temp_20) and (_coconut.isinstance(_coconut_match_temp_18, Mempty)):  #203 (line in Coconut source)
                        _coconut_match_temp_21 = (_coconut_tuple_len(_coconut_match_temp_18) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_18) <= _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_18, i) == _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_18, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_18) == 0  #203 (line in Coconut source)
                        if _coconut_match_temp_21:  #203 (line in Coconut source)
                            _coconut_match_check_0 = True  #203 (line in Coconut source)

                if not _coconut_match_check_0:  #203 (line in Coconut source)
                    if (not _coconut_match_temp_20) and (_coconut.isinstance(_coconut_match_temp_18, Mempty)):  #203 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_self_match(Mempty, _coconut_match_temp_18)  # type: _coconut.bool  #203 (line in Coconut source)
                        _coconut_match_check_0 = True  #203 (line in Coconut source)
                    if _coconut_match_check_0:  #203 (line in Coconut source)
                        _coconut_match_check_0 = False  #203 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #203 (line in Coconut source)
                            if _coconut_match_temp_22:  #203 (line in Coconut source)
                                _coconut_match_check_0 = True  #203 (line in Coconut source)

                        if not _coconut_match_check_0:  #203 (line in Coconut source)
                            if not _coconut_match_temp_22:  #203 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut.getattr(Mempty, '__match_args__', ())  # type: _coconut.typing.Any  #203 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_23, _coconut.tuple):  #203 (line in Coconut source)
                                    raise _coconut.TypeError("Mempty.__match_args__ must be a tuple")  #203 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_23) < 0:  #203 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Mempty' only supports %s)" % (_coconut.len(_coconut_match_temp_23),))  #203 (line in Coconut source)
                                _coconut_match_check_0 = True  #203 (line in Coconut source)





            if _coconut_match_check_0:  #203 (line in Coconut source)

                    return "mempty"  #203 (line in Coconut source)

        if not _coconut_match_check_0:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #204 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #204 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #204 (line in Coconut source)
                _coconut_match_temp_25 = Empty  #204 (line in Coconut source)
                _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_25, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_25)  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                _coconut_match_check_0 = False  #204 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #204 (line in Coconut source)
                    if (_coconut_match_temp_26) and (_coconut.isinstance(_coconut_match_temp_24, Empty)):  #204 (line in Coconut source)
                        _coconut_match_temp_27 = (_coconut_tuple_len(_coconut_match_temp_24) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_24, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_24) <= _coconut.len(_coconut.getattr(_coconut_match_temp_24, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_24, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_24, i) == _coconut.getattr(_coconut_match_temp_24, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_24, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_24, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_24) == 0  #204 (line in Coconut source)
                        if _coconut_match_temp_27:  #204 (line in Coconut source)
                            _coconut_match_check_0 = True  #204 (line in Coconut source)

                if not _coconut_match_check_0:  #204 (line in Coconut source)
                    if (not _coconut_match_temp_26) and (_coconut.isinstance(_coconut_match_temp_24, Empty)):  #204 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_self_match(Empty, _coconut_match_temp_24)  # type: _coconut.bool  #204 (line in Coconut source)
                        _coconut_match_check_0 = True  #204 (line in Coconut source)
                    if _coconut_match_check_0:  #204 (line in Coconut source)
                        _coconut_match_check_0 = False  #204 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #204 (line in Coconut source)
                            if _coconut_match_temp_28:  #204 (line in Coconut source)
                                _coconut_match_check_0 = True  #204 (line in Coconut source)

                        if not _coconut_match_check_0:  #204 (line in Coconut source)
                            if not _coconut_match_temp_28:  #204 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut.getattr(Empty, '__match_args__', ())  # type: _coconut.typing.Any  #204 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple):  #204 (line in Coconut source)
                                    raise _coconut.TypeError("Empty.__match_args__ must be a tuple")  #204 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_29) < 0:  #204 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_29),))  #204 (line in Coconut source)
                                _coconut_match_check_0 = True  #204 (line in Coconut source)





            if _coconut_match_check_0:  #204 (line in Coconut source)

                    return "empty"  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #205 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                x = _coconut_sentinel  #205 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #205 (line in Coconut source)
                    x = _coconut_match_set_name_x  #205 (line in Coconut source)

            if _coconut_match_check_0:  #205 (line in Coconut source)

                    return repr(x)  #205 (line in Coconut source)



        if _coconut_match_check_0 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_polymorphic:', _coconut_match_args)  #199 (line in Coconut source)




def showsPrec(d: int, x: T.Any) -> ShowS:  #208 (line in Coconut source)
    """
    showsPrec :: Show a => Int -> a -> ShowS
    -- d is the operator precedence of the enclosing context (0-11), which
    --  decides whether x needs parentheses (function application is 10)
    """  #213 (line in Coconut source)
    return lambda s: showPrec(d, x) + s  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec)  #208 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def show(x: T.Any) -> str:  #217 (line in Coconut source)
    """
    show :: Show a => a -> String
    -- show gives Haskell syntax, e.g. show(Just([1, 2])) == "Just [1,2]"
    --  (see repr for Python syntax)
    """  #222 (line in Coconut source)
    return _coconut_tail_call(showPrec, 0, x)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #217 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def shows(x: T.Any) -> ShowS:  #226 (line in Coconut source)
    """
    shows :: Show a => a -> ShowS
    """  #229 (line in Coconut source)
    return _coconut_tail_call(showsPrec, 0, x)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows)  #226 (line in Coconut source)


def showList(xs: _coconut.typing.Iterable[T.Any]) -> ShowS:  #233 (line in Coconut source)
    """
    showList :: Show a => [a] -> ShowS
    """  #236 (line in Coconut source)
    return lambda s: _show_items(xs, "[", "]") + s  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showList)  #233 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #240 (line in Coconut source)

def showListWith(showx: _coconut.typing.Callable[[_coconut_typevar_A_0], ShowS], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> ShowS:  #240 (line in Coconut source)
    """
    import Text.Show
    showListWith :: (a -> ShowS) -> [a] -> ShowS
    """  #244 (line in Coconut source)
    return lambda s: "[" + ",".join((showx(x)("") for x in xs)) + "]" + s  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showListWith)  #240 (line in Coconut source)


def showString(x: str) -> ShowS:  #248 (line in Coconut source)
    """
    showString :: String -> ShowS
    """  #251 (line in Coconut source)
    return lambda s: x + s  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showString)  #248 (line in Coconut source)


def showChar(c: str) -> ShowS:  #255 (line in Coconut source)
    """
    showChar :: Char -> ShowS
    """  #258 (line in Coconut source)
    return lambda s: c + s  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showChar)  #255 (line in Coconut source)


def showParen(parens: bool, showFunc: ShowS) -> ShowS:  #262 (line in Coconut source)
    """
    showParen :: Bool -> ShowS -> ShowS
    """  #265 (line in Coconut source)
    return lambda s: "(" + showFunc(")" + s) if parens else showFunc(s)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showParen)  #262 (line in Coconut source)


def showSpace(s: str) -> str:  #269 (line in Coconut source)
    """
    import GHC.Show
    showSpace :: ShowS
    """  #273 (line in Coconut source)
    return " " + s  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSpace)  #269 (line in Coconut source)


__all__ = ["Show", "ShowS", "showLitString", "showLitChar", "showFloat", "showPrec", "showsPrec", "show", "shows", "showList", "showListWith", "showString", "showChar", "showParen", "showSpace"]  #277 (line in Coconut source)
