#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce5e7abe

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/base/show.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Show type class: converting values to Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.classes import _is_data  #15 (line in Coconut source)
from prelude.base.deriving import Show  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import Polymorphic  #17 (line in Coconut source)
from prelude.base.classes import Pure  #17 (line in Coconut source)
from prelude.base.classes import Fail  #17 (line in Coconut source)
from prelude.base.classes import Mempty  #17 (line in Coconut source)
from prelude.base.classes import Empty  #17 (line in Coconut source)


#: type ShowS = String -> String
if TYPE_CHECKING:  #21 (line in Coconut source)
    ShowS = _coconut.TypeAliasType("ShowS", '_coconut.typing.Callable[[str], str]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    ShowS = _coconut_type_alias('ShowS', '_coconut.typing.Callable[[str], str]', _coconut.globals())  #21 (line in Coconut source)



# Literals:

_char_escapes: T.Dict[str, str] = {  #26 (line in Coconut source)
    "\\": "\\\\",  #27 (line in Coconut source)
    "\n": "\\n",  #28 (line in Coconut source)
    "\t": "\\t",  #29 (line in Coconut source)
    "\r": "\\r",  #30 (line in Coconut source)
    "\a": "\\a",  #31 (line in Coconut source)
    "\b": "\\b",  #32 (line in Coconut source)
    "\f": "\\f",  #33 (line in Coconut source)
    "\v": "\\v",  #34 (line in Coconut source)
    "\x00": "\\NUL",  #35 (line in Coconut source)
    "\x7f": "\\DEL"}  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)

_ascii_names: T.Tuple[str, ...] = (  #39 (line in Coconut source)
    "NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT",  #40 (line in Coconut source)
    "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB",  #41 (line in Coconut source)
    "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    def _escape_char(c: str) -> str:  #46 (line in Coconut source)

        if c in _char_escapes:  #48 (line in Coconut source)
            return _char_escapes[c]  #48 (line in Coconut source)
        if ord(c) < 32:  #49 (line in Coconut source)
            return "\\" + _ascii_names[ord(c)]  #49 (line in Coconut source)
        if ord(c) > 126:  #50 (line in Coconut source)
            return "\\" + str(ord(c))  #50 (line in Coconut source)
        return c  #51 (line in Coconut source)


else:  #46 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": 'str', "return": 'str'})  #46 (line in Coconut source)
    def _escape_char(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #48 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                c = _coconut_match_set_name_c  #48 (line in Coconut source)
                if c in _char_escapes:  #48 (line in Coconut source)

                    return _char_escapes[c]  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut_match_check_0 = False  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #49 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                c = _coconut_match_set_name_c  #49 (line in Coconut source)
                if ord(c) < 32:  #49 (line in Coconut source)

                    return "\\" + _ascii_names[ord(c)]  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #50 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_2  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                c = _coconut_match_set_name_c  #50 (line in Coconut source)
                if ord(c) > 126:  #50 (line in Coconut source)

                    return "\\" + str(ord(c))  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #51 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_3  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                c = _coconut_match_set_name_c  #51 (line in Coconut source)

                return c  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _escape_char:', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




def showLitString(s: str) -> str:  #54 (line in Coconut source)
    """
    The Haskell string literal for s, e.g. showLitString('a"b') == '"a\\"b"'.
    """  #57 (line in Coconut source)
    return '"' + "".join(  #58 (line in Coconut source)
        ((r"\&" if _runs_on(before, c) else "") + ('\\"' if c == '"' else _escape_char(c))  #59 (line in Coconut source)
        for before, c in zip(" " + s, s))  #60 (line in Coconut source)
        ) + '"'  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitString)  #54 (line in Coconut source)


def _runs_on(before: str, c: str) -> bool:  #64 (line in Coconut source)
    """Whether c would be taken as part of the escape before it (as a digit of a number, or the H of \\SOH)."""  #65 (line in Coconut source)
    return before > "\x7f" and c in "0123456789" or before == "\x0e" and c == "H"  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs_on)  #64 (line in Coconut source)


def showLitChar(c: str) -> str:  #69 (line in Coconut source)
    """
    The Haskell character literal for c, e.g. showLitChar("'") == "'\\\\''".
    """  #72 (line in Coconut source)
    return "'" + ("\\'" if c == "'" else _escape_char(c)) + "'"  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitChar)  #69 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    def showFloat(x: float) -> str:  #76 (line in Coconut source)
        """
    Show a float as Haskell does: in fixed notation for 0.1 <= |x| < 10^7,
    and in scientific notation otherwise (e.g. "1.0e-2", "1.0e7").
    """  #76 (line in Coconut source)

        if x != x:  #82 (line in Coconut source)
            return "NaN"  #82 (line in Coconut source)
        if x == float("inf"):  #83 (line in Coconut source)
            return "Infinity"  #83 (line in Coconut source)
        if x == float("-inf"):  #84 (line in Coconut source)
            return "-Infinity"  #84 (line in Coconut source)
        if x == 0:  #85 (line in Coconut source)
            return "-0.0" if str(x).startswith("-") else "0.0"  #85 (line in Coconut source)
        sign = "-" if x < 0 else ""  #87 (line in Coconut source)
        digits_tuple = _Decimal(repr(abs(x))).normalize().as_tuple()  #88 (line in Coconut source)
        digits = "".join((str(d) for d in digits_tuple.digits))  #89 (line in Coconut source)
        exp10 = len(digits) + T.cast(int, digits_tuple.exponent)  # x = 0.digits * 10^exp10  #90 (line in Coconut source)
        return (  #91 (line in Coconut source)
            sign + (digits[:exp10].ljust(exp10, "0") or "0") + "." + (digits[exp10:] or "0") if 0 <= exp10 <= 7  #92 (line in Coconut source)
            else sign + digits[0] + "." + (digits[1:] or "0") + "e" + str(exp10 - 1))  #93 (line in Coconut source)


# showsPrec:


else:  #76 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'float', "return": 'str'})  #76 (line in Coconut source)
    def showFloat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    Show a float as Haskell does: in fixed notation for 0.1 <= |x| < 10^7,
    and in scientific notation otherwise (e.g. "1.0e-2", "1.0e7").
    """  #76 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                if x != x:  #82 (line in Coconut source)

                    return "NaN"  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_check_1 = False  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)
                if x == float("inf"):  #83 (line in Coconut source)

                    return "Infinity"  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_1 = False  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)
                if x == float("-inf"):  #84 (line in Coconut source)

                    return "-Infinity"  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_1 = False  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                if x == 0:  #85 (line in Coconut source)

                    return "-0.0" if str(x).startswith("-") else "0.0"  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_1 = False  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)

                sign = "-" if x < 0 else ""  #87 (line in Coconut source)
                digits_tuple = _Decimal(repr(abs(x))).normalize().as_tuple()  #88 (line in Coconut source)
                digits = "".join((str(d) for d in digits_tuple.digits))  #89 (line in Coconut source)
                exp10 = len(digits) + T.cast(int, digits_tuple.exponent)  # x = 0.digits * 10^exp10  #90 (line in Coconut source)
                return (sign + (digits[:exp10].ljust(exp10, "0") or "0") + "." + (digits[exp10:] or "0") if 0 <= exp10 <= 7  #92 (line in Coconut source)
                    else sign + digits[0] + "." + (digits[1:] or "0") + "e" + str(exp10 - 1))  #93 (line in Coconut source)






        if _coconut_match_check_1 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showFloat:', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




def _paren(cond: bool, s: str) -> str:  #100 (line in Coconut source)
    return "(" + s + ")" if cond else s  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #100 (line in Coconut source)


def _show_items(items: _coconut.typing.Iterable[T.Any], open_: str, close: str) -> str:  #104 (line in Coconut source)
    return open_ + ",".join((showPrec(0, x) for x in items)) + close  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_items)  #104 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any], key: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #108 (line in Coconut source)
    """Sort xs by key (as Haskell's Map and Set always are), if the keys are comparable."""  #109 (line in Coconut source)
    try:  #110 (line in Coconut source)
        return sorted(xs, key=key)  #111 (line in Coconut source)
    except TypeError:  #112 (line in Coconut source)
        return list(xs)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #108 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def showPrec(d: int, x: T.Any) -> str:  #116 (line in Coconut source)
        """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #116 (line in Coconut source)

        _coconut_case_x_0 = x  #121 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__showsPrec__"):  #121 (line in Coconut source)
            return method(_coconut_case_x_0, "__showsPrec__")(d)("")  #121 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #122 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__show__"):  #122 (line in Coconut source)
            return method(_coconut_case_x_1, "__show__")()  #122 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #123 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #123 (line in Coconut source)
            return _show_polymorphic(d, _coconut_case_x_2)  #123 (line in Coconut source)
        if x is None:  #124 (line in Coconut source)
            return "()"  #124 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #125 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #125 (line in Coconut source)
            return "True" if _coconut_case_x_3 else "False"  #125 (line in Coconut source)
        if _coconut.isinstance(x, int):  #126 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #126 (line in Coconut source)
            return _paren(d > 6 and _coconut_case_x_4 < 0, str(_coconut_case_x_4))  #126 (line in Coconut source)
        if _coconut.isinstance(x, float):  #127 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #127 (line in Coconut source)
            return _paren(d > 6 and (_coconut_case_x_5 < 0 or str(_coconut_case_x_5).startswith("-")), showFloat(_coconut_case_x_5))  #127 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #128 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #128 (line in Coconut source)
            return _paren(d > 7, showPrec(8, _coconut_case_x_6.numerator) + " % " + showPrec(8, _coconut_case_x_6.denominator))  #128 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #129 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #129 (line in Coconut source)
            return _paren(d > 6, showPrec(7, _coconut_case_x_7.real) + " :+ " + showPrec(7, _coconut_case_x_7.imag))  #129 (line in Coconut source)
        if _coconut.isinstance(x, str):  #130 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #130 (line in Coconut source)
            return showLitString(_coconut_case_x_8)  #130 (line in Coconut source)
        _coconut_case_item_0 = x  #131 (line in Coconut source)
        if _coconut.bool():  #131 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #131 (line in Coconut source)
            return _show_data(d, _coconut_case_x_9)  #131 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #132 (line in Coconut source)
        if (isinstance)(_coconut_case_x_10, tuple) and len(_coconut_case_x_10) == 1:  #132 (line in Coconut source)
            return _paren(d > 10, "MkSolo " + showPrec(11, _coconut_case_x_10[0]))  #132 (line in Coconut source)
        if _coconut.isinstance(x, tuple):  #133 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #133 (line in Coconut source)
            return _show_items(_coconut_case_x_11, "(", ")")  #133 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #134 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #134 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #134 (line in Coconut source)
            return _paren(  #134 (line in Coconut source)
                d > 10, "fromList " + _show_items(_sorted_if_possible(_coconut_case_x_12.items(), _coconut.operator.itemgetter((0))), "[", "]"))  #135 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #137 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #137 (line in Coconut source)
            return _paren(d > 10, "fromList " + _show_items(_sorted_if_possible(_coconut_case_x_13, ident), "[", "]"))  #137 (line in Coconut source)
        _coconut_case_item_1 = x  #138 (line in Coconut source)
        if _coconut.bool():  #138 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #138 (line in Coconut source)
            return showLitString(_coconut_case_x_14.decode("latin-1"))  #138 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #139 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #139 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #139 (line in Coconut source)
            return _show_items(_coconut_case_x_15, "[", "]")  #139 (line in Coconut source)
        _coconut_case_item_2 = x  #140 (line in Coconut source)
        if _coconut.bool():  #140 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #140 (line in Coconut source)
            from prelude.base.ioerror import _show_ioerror  #141 (line in Coconut source)
            return _show_ioerror(_coconut_case_x_16)  #142 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #143 (line in Coconut source)
        return repr(_coconut_case_x_17)  #143 (line in Coconut source)


else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('0 d, x', {"d": 'int', "x": 'T.Any', "return": 'str'})  #119 (line in Coconut source)
    def showPrec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #116 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_2:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #121 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_9  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                d = _coconut_match_set_name_d  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)
                if (defines)(x, "__showsPrec__"):  #121 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__showsPrec__")(d))("")  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_2 = False  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                if (defines)(x, "__show__"):  #122 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__show__"))()  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_2 = False  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #123 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_12  #123 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, Polymorphic):  #123 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_2 = True  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                d = _coconut_match_set_name_d  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)

                return _coconut_tail_call_of(_show_polymorphic)(d, x)  #123 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                if _coconut_match_args[1] is None:  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)

                return "()"  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, bool):  #125 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)

                return "True" if x else "False"  #125 (line in Coconut source)

        if not _coconut_match_check_2:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #126 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_15  #126 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, int):  #126 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_2 = True  #126 (line in Coconut source)
            if _coconut_match_check_2:  #126 (line in Coconut source)
                d = _coconut_match_set_name_d  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 6 and x < 0, str(x))  #126 (line in Coconut source)

        if not _coconut_match_check_2:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #127 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_17  #127 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, float):  #127 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_2 = True  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                d = _coconut_match_set_name_d  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 6 and (x < 0 or str(x).startswith("-")), showFloat(x))  #127 (line in Coconut source)

        if not _coconut_match_check_2:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #128 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_19  #128 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _Fraction):  #128 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_2 = True  #128 (line in Coconut source)
            if _coconut_match_check_2:  #128 (line in Coconut source)
                d = _coconut_match_set_name_d  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 7, showPrec(8, x.numerator) + " % " + showPrec(8, x.denominator))  #128 (line in Coconut source)

        if not _coconut_match_check_2:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #129 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_21  #129 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, complex):  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_2 = True  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                d = _coconut_match_set_name_d  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 6, showPrec(7, x.real) + " :+ " + showPrec(7, x.imag))  #129 (line in Coconut source)

        if not _coconut_match_check_2:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, str):  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_2 = True  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return _coconut_tail_call_of(showLitString)(x)  #130 (line in Coconut source)

        if not _coconut_match_check_2:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #131 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_24  #131 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_25):  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_2 = True  #131 (line in Coconut source)
            if _coconut_match_check_2:  #131 (line in Coconut source)
                d = _coconut_match_set_name_d  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(_show_data)(d, x)  #131 (line in Coconut source)

        if not _coconut_match_check_2:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #132 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #132 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_26  #132 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                d = _coconut_match_set_name_d  #132 (line in Coconut source)
                x = _coconut_match_set_name_x  #132 (line in Coconut source)
                if (isinstance)(x, tuple) and len(x) == 1:  #132 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 10, "MkSolo " + showPrec(11, x[0]))  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_2 = False  #132 (line in Coconut source)

        if not _coconut_match_check_2:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, tuple):  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_2 = True  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)

                return _coconut_tail_call_of(_show_items)(x, "(", ")")  #133 (line in Coconut source)

        if not _coconut_match_check_2:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #134 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #134 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_29  #134 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, _Mapping):  #134 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_2 = True  #134 (line in Coconut source)
            if _coconut_match_check_2:  #134 (line in Coconut source)
                d = _coconut_match_set_name_d  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(  #134 (line in Coconut source)
                    d > 10, "fromList " + _show_items(_sorted_if_possible(x.items(), _coconut.operator.itemgetter((0))), "[", "]"))  #135 (line in Coconut source)

        if not _coconut_match_check_2:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #137 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_31  #137 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, _Set):  #137 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_2 = True  #137 (line in Coconut source)
            if _coconut_match_check_2:  #137 (line in Coconut source)
                d = _coconut_match_set_name_d  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, "fromList " + _show_items(_sorted_if_possible(x, ident), "[", "]"))  #137 (line in Coconut source)

        if not _coconut_match_check_2:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_33, (bytes, bytearray)):  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_2 = True  #138 (line in Coconut source)
            if _coconut_match_check_2:  #138 (line in Coconut source)
                x = _coconut_match_set_name_x  #138 (line in Coconut source)

                return _coconut_tail_call_of(showLitString)(x.decode("latin-1"))  #138 (line in Coconut source)

        if not _coconut_match_check_2:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #139 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _Iterable):  #139 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_2 = True  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)

                return _coconut_tail_call_of(_show_items)(x, "[", "]")  #139 (line in Coconut source)

        if not _coconut_match_check_2:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #140 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_35, (OSError, EOFError)):  #140 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_2 = True  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)

                from prelude.base.ioerror import _show_ioerror  #141 (line in Coconut source)
                return _coconut_tail_call_of(_show_ioerror)(x)  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                x = _coconut_match_set_name_x  #143 (line in Coconut source)

                return repr(x)  #143 (line in Coconut source)



        if _coconut_match_check_2 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showPrec:', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _show_data(d: int, x: T.Any) -> str:  #146 (line in Coconut source)

        _coconut_case_x_18 = x  #148 (line in Coconut source)
        if not tuple.__len__(_coconut_case_x_18):  #148 (line in Coconut source)
            return type(_coconut_case_x_18).__name__  #148 (line in Coconut source)
        _coconut_case_x_19 = _coconut_sentinel  #149 (line in Coconut source)
        if getattr(_coconut_case_x_19, "__record_syntax__", False):  #149 (line in Coconut source)
            fields = zip(_coconut_case_x_19._fields, tuple.__iter__(_coconut_case_x_19))  #150 (line in Coconut source)
            return _paren(d > 10, type(_coconut_case_x_19).__name__ + " {" + ", ".join((f"{k} = {showPrec(0, v)}" for k, v in fields)) + "}")  #151 (line in Coconut source)
        _coconut_case_x_20 = _coconut_sentinel  #152 (line in Coconut source)
        return _paren(d > 10, type(_coconut_case_x_20).__name__ + "".join((" " + showPrec(11, f) for f in tuple.__iter__(_coconut_case_x_20))))  #152 (line in Coconut source)


else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('0 d, x', {"d": 'int', "x": 'T.Any', "return": 'str'})  #147 (line in Coconut source)
    def _show_data(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_3:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_3 = True  #148 (line in Coconut source)
            if _coconut_match_check_3:  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)
                if not tuple.__len__(x):  #148 (line in Coconut source)

                    return type(x).__name__  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_3 = False  #148 (line in Coconut source)

        if not _coconut_match_check_3:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #149 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_38  #149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_3 = True  #149 (line in Coconut source)
            if _coconut_match_check_3:  #149 (line in Coconut source)
                d = _coconut_match_set_name_d  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)
                if getattr(x, "__record_syntax__", False):  #149 (line in Coconut source)

                    fields = zip(x._fields, tuple.__iter__(x))  #150 (line in Coconut source)
                    return _coconut_tail_call_of(_paren)(d > 10, type(x).__name__ + " {" + ", ".join((f"{k} = {showPrec(0, v)}" for k, v in fields)) + "}")  #151 (line in Coconut source)
                else:  #149 (line in Coconut source)
                    _coconut_match_check_3 = False  #149 (line in Coconut source)

        if not _coconut_match_check_3:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #152 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_40  #152 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_3 = True  #152 (line in Coconut source)
            if _coconut_match_check_3:  #152 (line in Coconut source)
                d = _coconut_match_set_name_d  #152 (line in Coconut source)
                x = _coconut_match_set_name_x  #152 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, type(x).__name__ + "".join((" " + showPrec(11, f) for f in tuple.__iter__(x))))  #152 (line in Coconut source)



        if _coconut_match_check_3 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_data:', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)




if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def _show_polymorphic(d: int, x: Polymorphic) -> str:  #155 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        if _coconut.isinstance(x, Pure):  #157 (line in Coconut source)
            val = _coconut.fields_of(Pure)(x)[0]  #157 (line in Coconut source)
            return _paren(d > 10, "pure " + showPrec(11, val))  #157 (line in Coconut source)
        if _coconut.isinstance(x, Fail):  #158 (line in Coconut source)
            msg = _coconut.fields_of(Fail)(x)[0]  #158 (line in Coconut source)
            return _paren(d > 10, "fail " + showPrec(11, msg))  #158 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #159 (line in Coconut source)
            return "mempty"  #159 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Empty, _coconut.typing.cast(Empty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #160 (line in Coconut source)
            return "empty"  #160 (line in Coconut source)
        return repr(x)  #161 (line in Coconut source)


else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('0 d, x', {"d": 'int', "x": 'Polymorphic', "return": 'str'})  #156 (line in Coconut source)
    def _show_polymorphic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not _coconut_match_check_4:  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Pure):  #157 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_43[0]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_4 = True  #157 (line in Coconut source)
            if _coconut_match_check_4:  #157 (line in Coconut source)
                d = _coconut_match_set_name_d  #157 (line in Coconut source)
                val = _coconut_match_set_name_val  #157 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, "pure " + showPrec(11, val))  #157 (line in Coconut source)

        if not _coconut_match_check_4:  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Fail):  #158 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_45[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_4 = True  #158 (line in Coconut source)
            if _coconut_match_check_4:  #158 (line in Coconut source)
                d = _coconut_match_set_name_d  #158 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #158 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, "fail " + showPrec(11, msg))  #158 (line in Coconut source)

        if not _coconut_match_check_4:  #159 (line in Coconut source)
            if _coconut_match_args_len == 2:  #159 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Mempty):  #159 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_4 = True  #159 (line in Coconut source)
            if _coconut_match_check_4:  #159 (line in Coconut source)

                return "mempty"  #159 (line in Coconut source)

        if not _coconut_match_check_4:  #160 (line in Coconut source)
            if _coconut_match_args_len == 2:  #160 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Empty):  #160 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_4 = True  #160 (line in Coconut source)
            if _coconut_match_check_4:  #160 (line in Coconut source)

                return "empty"  #160 (line in Coconut source)

        if not _coconut_match_check_4:  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_50  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_4 = True  #161 (line in Coconut source)
            if _coconut_match_check_4:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return repr(x)  #161 (line in Coconut source)



        if _coconut_match_check_4 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_polymorphic:', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




def showsPrec(d: int, x: T.Any) -> ShowS:  #164 (line in Coconut source)
    """
    showsPrec :: Show a => Int -> a -> ShowS
    -- d is the operator precedence of the enclosing context (0-11), which
    --  decides whether x needs parentheses (function application is 10)
    """  #169 (line in Coconut source)
    return lambda s: showPrec(d, x) + s  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec)  #164 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def show(x: T.Any) -> str:  #173 (line in Coconut source)
    """
    show :: Show a => a -> String
    -- show gives Haskell syntax, e.g. show(Just([1, 2])) == "Just [1,2]"
    --  (see repr for Python syntax)
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(showPrec)(0, x)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #173 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def shows(x: T.Any) -> ShowS:  #182 (line in Coconut source)
    """
    shows :: Show a => a -> ShowS
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(showsPrec)(0, x)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows)  #182 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def showList(xs: _coconut.typing.Iterable[T.Any]) -> ShowS:  #189 (line in Coconut source)
        """
    showList :: Show a => [a] -> ShowS
    -- a list of Chars (a str) is shown as a string, as in Haskell
    """  #189 (line in Coconut source)

        if _coconut.isinstance(xs, str):  #195 (line in Coconut source)
            _coconut_case_xs_0 = xs  #195 (line in Coconut source)
            return shows(_coconut_case_xs_0)  #195 (line in Coconut source)
        return lambda s: _show_items(xs, "[", "]") + s  #196 (line in Coconut source)


else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": '_coconut.typing.Iterable[T.Any]', "return": 'ShowS'})  #193 (line in Coconut source)
    def showList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """
    showList :: Show a => [a] -> ShowS
    -- a list of Chars (a str) is shown as a string, as in Haskell
    """  #189 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #189 (line in Coconut source)
        if not _coconut_match_check_5:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #195 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, str):  #195 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_51  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_5 = True  #195 (line in Coconut source)
            if _coconut_match_check_5:  #195 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #195 (line in Coconut source)

                return _coconut_tail_call_of(shows)(xs)  #195 (line in Coconut source)

        if not _coconut_match_check_5:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #196 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_52  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_5 = True  #196 (line in Coconut source)
            if _coconut_match_check_5:  #196 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #196 (line in Coconut source)

                return lambda s: _show_items(xs, "[", "]") + s  #196 (line in Coconut source)



        if _coconut_match_check_5 is False:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showList:', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #199 (line in Coconut source)

def showListWith(showx: _coconut.typing.Callable[[_coconut_typevar_A_0], ShowS], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> ShowS:  #199 (line in Coconut source)
    """
    import Text.Show
    showListWith :: (a -> ShowS) -> [a] -> ShowS
    """  #203 (line in Coconut source)
    return lambda s: "[" + ",".join((showx(x)("") for x in xs)) + "]" + s  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showListWith)  #199 (line in Coconut source)


def showString(x: str) -> ShowS:  #207 (line in Coconut source)
    """
    showString :: String -> ShowS
    """  #210 (line in Coconut source)
    return lambda s: x + s  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showString)  #207 (line in Coconut source)


def showChar(c: str) -> ShowS:  #214 (line in Coconut source)
    """
    showChar :: Char -> ShowS
    """  #217 (line in Coconut source)
    return lambda s: c + s  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showChar)  #214 (line in Coconut source)


def showParen(parens: bool, showFunc: ShowS) -> ShowS:  #221 (line in Coconut source)
    """
    showParen :: Bool -> ShowS -> ShowS
    """  #224 (line in Coconut source)
    return lambda s: "(" + showFunc(")" + s) if parens else showFunc(s)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showParen)  #221 (line in Coconut source)


def showSpace(s: str) -> str:  #228 (line in Coconut source)
    """
    import GHC.Show
    showSpace :: ShowS
    """  #232 (line in Coconut source)
    return " " + s  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSpace)  #228 (line in Coconut source)


__all__ = [  #236 (line in Coconut source)
    "Show",  #237 (line in Coconut source)
    "ShowS",  #238 (line in Coconut source)
    "showLitString",  #239 (line in Coconut source)
    "showLitChar",  #240 (line in Coconut source)
    "showFloat",  #241 (line in Coconut source)
    "showPrec",  #242 (line in Coconut source)
    "showsPrec",  #243 (line in Coconut source)
    "show",  #244 (line in Coconut source)
    "shows",  #245 (line in Coconut source)
    "showList",  #246 (line in Coconut source)
    "showListWith",  #247 (line in Coconut source)
    "showString",  #248 (line in Coconut source)
    "showChar",  #249 (line in Coconut source)
    "showParen",  #250 (line in Coconut source)
    "showSpace"]  #251 (line in Coconut source)
