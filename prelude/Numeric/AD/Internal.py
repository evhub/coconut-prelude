#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2111942

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Numeric/AD/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The numbers that Numeric.AD's functions give to the functions that they
differentiate, which work out derivatives as they're computed with.

Everything that can be done to a number is in terms of _apply, which is given a
function of the numbers' values, and its derivative by each of them. What becomes
of those is up to the number:

- a Forward has the derivative by one variable, as a number;
- a Reverse is a place on a tape, which has the derivatives by each place that it
  was computed from, and is gone through backwards at the end;
- a Tower has every derivative by one variable, which are found from the
  derivatives' own derivatives when they're asked for, and in order for the
  whole tape, so it doesn't matter how long the computation was.

Each number belongs to the call that made it. If there are several, as when a
function that's differentiated differentiates another, the numbers of the
innermost call take those of the others to be constants, which are themselves
numbers that work out derivatives. (Haskell uses types to tell them apart.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



import itertools as _itertools  #22 (line in Coconut source)
import math as _math  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

from prelude.base.num import FloatingNumber  #26 (line in Coconut source)
from prelude.base.num import abs  #26 (line in Coconut source)
from prelude.base.num import acos  #26 (line in Coconut source)
from prelude.base.num import acosh  #26 (line in Coconut source)
from prelude.base.num import asin  #26 (line in Coconut source)
from prelude.base.num import asinh  #26 (line in Coconut source)
from prelude.base.num import atan  #26 (line in Coconut source)
from prelude.base.num import atan2  #26 (line in Coconut source)
from prelude.base.num import atanh  #26 (line in Coconut source)
from prelude.base.num import cos  #26 (line in Coconut source)
from prelude.base.num import cosh  #26 (line in Coconut source)
from prelude.base.num import exp  #26 (line in Coconut source)
from prelude.base.num import expm1  #26 (line in Coconut source)
from prelude.base.num import log  #26 (line in Coconut source)
from prelude.base.num import log1p  #26 (line in Coconut source)
from prelude.base.num import signum  #26 (line in Coconut source)
from prelude.base.num import sin  #26 (line in Coconut source)
from prelude.base.num import sinh  #26 (line in Coconut source)
from prelude.base.num import sqrt  #26 (line in Coconut source)
from prelude.base.num import tan  #26 (line in Coconut source)
from prelude.base.num import tanh  #26 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    Partials = _coconut.TypeAliasType("Partials", 'T.Tuple[_coconut.typing.Callable[..., T.Any], ...]')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    Partials = _coconut_type_alias('Partials', 'T.Tuple[_coconut.typing.Callable[..., T.Any], ...]', _coconut.globals())  #51 (line in Coconut source)



#: the derivatives of the functions of one number, given it and the result
_derivatives: T.Dict[str, (_coconut.typing.Tuple[(_coconut.typing.Callable[[T.Any], T.Any]), (_coconut.typing.Callable[[T.Any, T.Any], T.Any])])] = {  #55 (line in Coconut source)
    "neg": ((_coconut_minus), const(-1)),  #56 (line in Coconut source)
    "abs": (abs, lambda x, _: signum(x)),  #57 (line in Coconut source)
    "signum": (signum, const(0)),  #58 (line in Coconut source)
    "exp": (exp, lambda _, y: y),  #59 (line in Coconut source)
    "expm1": (expm1, lambda _, y: y + 1),  #60 (line in Coconut source)
    "log": (log, lambda x, _: 1 / x),  #61 (line in Coconut source)
    "log1p": (log1p, lambda x, _: 1 / (1 + x)),  #62 (line in Coconut source)
    "sqrt": (sqrt, lambda _, y: 1 / (2 * y)),  #63 (line in Coconut source)
    "sin": (sin, lambda x, _: cos(x)),  #64 (line in Coconut source)
    "cos": (cos, lambda x, _: -sin(x)),  #65 (line in Coconut source)
    "tan": (tan, lambda _, y: 1 + y * y),  #66 (line in Coconut source)
    "asin": (asin, lambda x, _: 1 / sqrt(1 - x * x)),  #67 (line in Coconut source)
    "acos": (acos, lambda x, _: -1 / sqrt(1 - x * x)),  #68 (line in Coconut source)
    "atan": (atan, lambda x, _: 1 / (1 + x * x)),  #69 (line in Coconut source)
    "sinh": (sinh, lambda x, _: cosh(x)),  #70 (line in Coconut source)
    "cosh": (cosh, lambda x, _: sinh(x)),  #71 (line in Coconut source)
    "tanh": (tanh, lambda _, y: 1 - y * y),  #72 (line in Coconut source)
    "asinh": (asinh, lambda x, _: 1 / sqrt(1 + x * x)),  #73 (line in Coconut source)
    "acosh": (acosh, lambda x, _: 1 / sqrt(x * x - 1)),  #74 (line in Coconut source)
    "atanh": (atanh, lambda x, _: 1 / (1 - x * x))}  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


class ADNumber(FloatingNumber):  #79 (line in Coconut source)
    """
    A number that works out derivatives: its value, and the number of the call
    that it belongs to, which is higher for an inner call.
    """  #83 (line in Coconut source)
    # It has no __float__, so that a function that only knows floats raises an
    #  error, instead of taking the number for a constant.

    def __init__(self, primal: T.Any, level: int) -> None:  #87 (line in Coconut source)
        self.primal = primal  # NOQA (setting the fields of a new object)  #88 (line in Coconut source)
        self.level = level  # NOQA (setting the fields of a new object)  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def _lifted(  #91 (line in Coconut source)
        self,  #92 (line in Coconut source)
        name: str,  #93 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any],  #94 (line in Coconut source)
        partials: Partials,  #95 (line in Coconut source)
        args: T.Tuple[T.Any, ...]  #96 (line in Coconut source)
        ) -> T.Any:  #97 (line in Coconut source)
        """The result of func(*args), where this is one of the args."""  #98 (line in Coconut source)
        _coconut_where_values_0 = tuple((_value(self.level, x) for x in args))  #107 (line in Coconut source)
        _coconut_where_y_0 = func(*_coconut_where_values_0)  #108 (line in Coconut source)

        return _coconut_tail_call_of(self._derived)(  #99 (line in Coconut source)
            _coconut_where_y_0, [  #100 (line in Coconut source)
                (x, partial(*_coconut_where_values_0, _coconut_where_y_0))  #102 (line in Coconut source)
                for x, partial in zip(args, partials)  #103 (line in Coconut source)
                if _is_active(self.level, x)])  #104 (line in Coconut source)


    def _derived(self, y: T.Any, terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #110 (line in Coconut source)
        """The number of value y, given the numbers it's computed from and its derivative by each."""  #111 (line in Coconut source)
        raise NotImplementedError(type(self).__name__ + "._derived")  #112 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #114 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #114 (line in Coconut source)
            "add", (_coconut.operator.add), (const(1), const(1)), self, other)  #115 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #118 (line in Coconut source)
        return _coconut_tail_call_of(self.__add__)(other)  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #120 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #120 (line in Coconut source)
            "sub", (_coconut_minus), (const(1), const(-1)), self, other)  #121 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #124 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #124 (line in Coconut source)
            "sub", (_coconut_minus), (const(1), const(-1)), other, self)  #125 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #128 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #128 (line in Coconut source)
            "mul", (_coconut.operator.mul), _by_product, self, other)  #129 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #132 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #132 (line in Coconut source)
            "mul", (_coconut.operator.mul), _by_product, other, self)  #133 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #136 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #136 (line in Coconut source)
            "div", (_coconut.operator.truediv), _by_quotient, self, other)  #137 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #140 (line in Coconut source)
            "div", (_coconut.operator.truediv), _by_quotient, other, self)  #141 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Any:  #144 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, other)  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Any:  #146 (line in Coconut source)
        return _coconut_tail_call_of(_power)(other, self)  #146 (line in Coconut source)


    @_coconut_tco  #148 (line in Coconut source)
    def __atan2__(self, x: T.Any) -> T.Any:  #148 (line in Coconut source)
        return _coconut_tail_call_of(_binary)("atan2", atan2, _by_atan2, self, x)  #148 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def __ratan2__(self, y: T.Any) -> T.Any:  #150 (line in Coconut source)
        return _coconut_tail_call_of(_binary)("atan2", atan2, _by_atan2, y, self)  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def __neg__(self) -> T.Any:  #152 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("neg", self)  #152 (line in Coconut source)


    def __pos__(self) -> T.Any:  #154 (line in Coconut source)
        return self  #154 (line in Coconut source)


    @_coconut_tco  #156 (line in Coconut source)
    def __abs__(self) -> T.Any:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("abs", self)  #156 (line in Coconut source)


    @_coconut_tco  #158 (line in Coconut source)
    def __signum__(self) -> T.Any:  #158 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("signum", self)  #158 (line in Coconut source)


    @_coconut_tco  #160 (line in Coconut source)
    def __exp__(self) -> T.Any:  #160 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("exp", self)  #160 (line in Coconut source)


    @_coconut_tco  #162 (line in Coconut source)
    def __expm1__(self) -> T.Any:  #162 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("expm1", self)  #162 (line in Coconut source)


    @_coconut_tco  #164 (line in Coconut source)
    def __log__(self) -> T.Any:  #164 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("log", self)  #164 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __log1p__(self) -> T.Any:  #166 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("log1p", self)  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __sqrt__(self) -> T.Any:  #168 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("sqrt", self)  #168 (line in Coconut source)


    @_coconut_tco  #170 (line in Coconut source)
    def __sin__(self) -> T.Any:  #170 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("sin", self)  #170 (line in Coconut source)


    @_coconut_tco  #172 (line in Coconut source)
    def __cos__(self) -> T.Any:  #172 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("cos", self)  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def __tan__(self) -> T.Any:  #174 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("tan", self)  #174 (line in Coconut source)


    @_coconut_tco  #176 (line in Coconut source)
    def __asin__(self) -> T.Any:  #176 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("asin", self)  #176 (line in Coconut source)


    @_coconut_tco  #178 (line in Coconut source)
    def __acos__(self) -> T.Any:  #178 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("acos", self)  #178 (line in Coconut source)


    @_coconut_tco  #180 (line in Coconut source)
    def __atan__(self) -> T.Any:  #180 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("atan", self)  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def __sinh__(self) -> T.Any:  #182 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("sinh", self)  #182 (line in Coconut source)


    @_coconut_tco  #184 (line in Coconut source)
    def __cosh__(self) -> T.Any:  #184 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("cosh", self)  #184 (line in Coconut source)


    @_coconut_tco  #186 (line in Coconut source)
    def __tanh__(self) -> T.Any:  #186 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("tanh", self)  #186 (line in Coconut source)


    @_coconut_tco  #188 (line in Coconut source)
    def __asinh__(self) -> T.Any:  #188 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("asinh", self)  #188 (line in Coconut source)


    @_coconut_tco  #190 (line in Coconut source)
    def __acosh__(self) -> T.Any:  #190 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("acosh", self)  #190 (line in Coconut source)


    @_coconut_tco  #192 (line in Coconut source)
    def __atanh__(self) -> T.Any:  #192 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("atanh", self)  #192 (line in Coconut source)

    # What only depends on the value, since its derivative is 0 or it isn't a number:


    def __isNaN__(self) -> bool:  #196 (line in Coconut source)
        _coconut_where_x_0 = value(self)  #197 (line in Coconut source)

        return (_coconut_where_x_0 != _coconut_where_x_0)  #196 (line in Coconut source)


    @_coconut_tco  #199 (line in Coconut source)
    def __isInfinite__(self) -> bool:  #199 (line in Coconut source)
        return _coconut_tail_call_of(_math.isinf)(value(self))  #199 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #201 (line in Coconut source)
        return value(self) == value(other)  #201 (line in Coconut source)


    def __hash__(self) -> int:  #203 (line in Coconut source)
        return hash(value(self))  #203 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #205 (line in Coconut source)
        return value(self) < value(other)  #205 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #207 (line in Coconut source)
        return value(self) <= value(other)  #207 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #209 (line in Coconut source)
        return value(self) > value(other)  #209 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #211 (line in Coconut source)
        return value(self) >= value(other)  #211 (line in Coconut source)


    def __bool__(self) -> bool:  #213 (line in Coconut source)
        return bool(value(self))  #213 (line in Coconut source)


    def __int__(self) -> int:  #215 (line in Coconut source)
        return int(value(self))  #215 (line in Coconut source)


    def __trunc__(self) -> int:  #217 (line in Coconut source)
        return int(value(self))  #217 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def __floor__(self) -> int:  #219 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(value(self))  #219 (line in Coconut source)


    @_coconut_tco  #221 (line in Coconut source)
    def __ceil__(self) -> int:  #221 (line in Coconut source)
        return _coconut_tail_call_of(_math.ceil)(value(self))  #221 (line in Coconut source)


    def __round__(self, ndigits: _coconut.typing.Optional[int]=None) -> T.Any:  #223 (line in Coconut source)
        return round(value(self), ndigits)  #223 (line in Coconut source)


    def __floordiv__(self, other: T.Any) -> T.Any:  #225 (line in Coconut source)
        return value(self) // value(other)  #225 (line in Coconut source)


    def __rfloordiv__(self, other: T.Any) -> T.Any:  #227 (line in Coconut source)
        return value(other) // value(self)  #227 (line in Coconut source)


    def __mod__(self, other: T.Any) -> T.Any:  #229 (line in Coconut source)
        return self - other * self.__floordiv__(other)  #229 (line in Coconut source)


    def __rmod__(self, other: T.Any) -> T.Any:  #231 (line in Coconut source)
        return other - self * self.__rfloordiv__(other)  #231 (line in Coconut source)


    def __repr__(self) -> str:  #233 (line in Coconut source)
        return repr(value(self))  #233 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #233 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #233 (line in Coconut source)

_by_product: Partials = (lambda x, y, xy: y, lambda x, y, xy: x)  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)
_by_quotient: Partials = (lambda x, y, q: 1 / y, lambda x, y, q: -q / y)  #237 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)
_by_quotient_of_towers: Partials = (  #238 (line in Coconut source)
    lambda x, y, q: _reciprocal(y), lambda x, y, q: -q * _reciprocal(y))  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)
_by_atan2: Partials = (  #241 (line in Coconut source)
    lambda y, x, angle: x / (x * x + y * y), lambda y, x, angle: -y / (x * x + y * y))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


if TYPE_CHECKING:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def value(x: T.Any) -> T.Any:  #246 (line in Coconut source)
        """
    The plain number that a number that works out derivatives is, without any
    of the derivatives.
    """  #246 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(ADNumber, _coconut.typing.cast(ADNumber, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #252 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #252 (line in Coconut source)
            _coconut_case_x_0 = x  #252 (line in Coconut source)
            return value(_coconut_case_x_0.primal)  #252 (line in Coconut source)
        return x  #253 (line in Coconut source)


else:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #246 (line in Coconut source)
    def value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        """
    The plain number that a number that works out derivatives is, without any
    of the derivatives.
    """  #246 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #246 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #246 (line in Coconut source)
        while True:  #246 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #246 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #246 (line in Coconut source)
            if not _coconut_match_check_0:  #252 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #252 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, ADNumber):  #252 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_0 = True  #252 (line in Coconut source)
                if _coconut_match_check_0:  #252 (line in Coconut source)
                    x = _coconut_match_set_name_x  #252 (line in Coconut source)

                    try:  #252 (line in Coconut source)
                        _coconut_tre_check_0 = value is _coconut_recursive_func_0  #252 (line in Coconut source)
                    except _coconut.NameError:  #252 (line in Coconut source)
                        _coconut_tre_check_0 = False  #252 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #252 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.primal)  #252 (line in Coconut source)
                        continue  #252 (line in Coconut source)
                    else:  #252 (line in Coconut source)
                        return _coconut_tail_call_of(value)(x.primal)  #252 (line in Coconut source)


            if not _coconut_match_check_0:  #253 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #253 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #253 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_0 = True  #253 (line in Coconut source)
                if _coconut_match_check_0:  #253 (line in Coconut source)
                    x = _coconut_match_set_name_x  #253 (line in Coconut source)

                    return x  #253 (line in Coconut source)



            if _coconut_match_check_0 is False:  #246 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def value', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)
            return None  #246 (line in Coconut source)

    _coconut_recursive_func_0 = value  #246 (line in Coconut source)



def _is_active(level: int, x: T.Any) -> bool:  #256 (line in Coconut source)
    """Whether x is one of the numbers of a call, rather than a constant in it."""  #257 (line in Coconut source)
    return (isinstance)(x, ADNumber) and x.level == level  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_active)  #256 (line in Coconut source)


def _value(level: int, x: T.Any) -> T.Any:  #261 (line in Coconut source)
    return x.primal if _is_active(level, x) else x  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #261 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _apply(  #265 (line in Coconut source)
    name: str,  #266 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #267 (line in Coconut source)
    partials: Partials,  #268 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #269 (line in Coconut source)
    ) -> T.Any:  #270 (line in Coconut source)
    """func(*args), as a number of the innermost call that has any of the args."""  #271 (line in Coconut source)
    _coconut_where_innermost_0 = reduce(  #273 (line in Coconut source)
        lambda x, y: y if y.level > x.level else x,  #274 (line in Coconut source)
        filter(_coconut_complex_partial((isinstance), {1: ADNumber}, 2, ()), args))  #275 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_innermost_0._lifted)(name, func, partials, args)  #272 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply)  #265 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _unary(name: str, x: ADNumber) -> T.Any:  #279 (line in Coconut source)
    _coconut_where_func_0, _coconut_where_derivative_0 = _derivatives[name]  #281 (line in Coconut source)


    return _coconut_tail_call_of(_apply)(name, _coconut_where_func_0, (_coconut_where_derivative_0,), (x,))  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unary)  #279 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    def _binary(name: str, func: _coconut.typing.Callable[..., T.Any], partials: Partials, x: T.Any, y: T.Any) -> T.Any:  #284 (line in Coconut source)

        _coconut_case_x_1 = x  #292 (line in Coconut source)
        _coconut_case_y_0 = y  #292 (line in Coconut source)
        if _is_number(_coconut_case_x_1) and _is_number(_coconut_case_y_0):  #297 (line in Coconut source)
            return _apply(name, func, partials, (_coconut_case_x_1, _coconut_case_y_0))  #298 (line in Coconut source)
        return NotImplemented  #299 (line in Coconut source)


else:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    @_coconut_match_params('0 name, func, partials, x, y', {"name": 'str', "func": '_coconut.typing.Callable[..., T.Any]', "partials": 'Partials', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #284 (line in Coconut source)
    def _binary(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #284 (line in Coconut source)
        if not _coconut_match_check_1:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("y" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #292 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #292 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #292 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #292 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("y")  #292 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2  #292 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #292 (line in Coconut source)
                _coconut_match_set_name_partials = _coconut_match_temp_4  #292 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #292 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #292 (line in Coconut source)
                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                    _coconut_match_check_1 = True  #292 (line in Coconut source)
            if _coconut_match_check_1:  #292 (line in Coconut source)
                name = _coconut_match_set_name_name  #292 (line in Coconut source)
                func = _coconut_match_set_name_func  #292 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #292 (line in Coconut source)
                x = _coconut_match_set_name_x  #292 (line in Coconut source)
                y = _coconut_match_set_name_y  #292 (line in Coconut source)
                if _is_number(x) and _is_number(y):  #297 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(name, func, partials, (x, y))  #298 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut_match_check_1 = False  #292 (line in Coconut source)

        if not _coconut_match_check_1:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 5:  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_1 = True  #299 (line in Coconut source)
            if _coconut_match_check_1:  #299 (line in Coconut source)

                return NotImplemented  #299 (line in Coconut source)



        if _coconut_match_check_1 is False:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _binary', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)




if TYPE_CHECKING:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    def _reciprocal(x: T.Any) -> T.Any:  #302 (line in Coconut source)
        """
    1 / x, whose derivative is only made of products: the derivative of a
    quotient has a quotient in it, so a tower of them would go on forever.
    """  #302 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(ADNumber, _coconut.typing.cast(ADNumber, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #308 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #308 (line in Coconut source)
            _coconut_case_x_2 = x  #308 (line in Coconut source)
            return _apply(  #308 (line in Coconut source)
                "reciprocal", (_coconut_left_section(_coconut.operator.truediv, 1)), (lambda _, r: -r * r,), (_coconut_case_x_2,))  #309 (line in Coconut source)
        return 1 / x  #311 (line in Coconut source)


else:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #302 (line in Coconut source)
    def _reciprocal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
        """
    1 / x, whose derivative is only made of products: the derivative of a
    quotient has a quotient in it, so a tower of them would go on forever.
    """  #302 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #302 (line in Coconut source)
        if not _coconut_match_check_2:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #308 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, ADNumber):  #308 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_2 = True  #308 (line in Coconut source)
            if _coconut_match_check_2:  #308 (line in Coconut source)
                x = _coconut_match_set_name_x  #308 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(  #308 (line in Coconut source)
                    "reciprocal", (_coconut_left_section(_coconut.operator.truediv, 1)), (lambda _, r: -r * r,), (x,))  #309 (line in Coconut source)

        if not _coconut_match_check_2:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #311 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_match_check_2:  #311 (line in Coconut source)
                x = _coconut_match_set_name_x  #311 (line in Coconut source)

                return 1 / x  #311 (line in Coconut source)



        if _coconut_match_check_2 is False:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reciprocal', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)




def _is_number(x: T.Any) -> bool:  #314 (line in Coconut source)
    """Whether x can be a constant: anything that isn't a vector, or some other container of numbers."""  #315 (line in Coconut source)
    return (isinstance)(x, ADNumber) or not (hasattr)(x, "__iter__")  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #314 (line in Coconut source)


if TYPE_CHECKING:  #319 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    def _power(x: T.Any, n: T.Any) -> T.Any:  #319 (line in Coconut source)

        _coconut_case_x_3 = x  #321 (line in Coconut source)
        _coconut_case_n_0 = n  #321 (line in Coconut source)
        if not (_is_number(_coconut_case_x_3) and _is_number(_coconut_case_n_0)):  #321 (line in Coconut source)
            return NotImplemented  #321 (line in Coconut source)
        _coconut_case_item_0 = n  #322 (line in Coconut source)
        if _coconut.bool():  #322 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, int)  #322 (line in Coconut source)
            _coconut_case_x_4 = x  #322 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_0  #322 (line in Coconut source)
            if _coconut_case_n_1 == 0:  #322 (line in Coconut source)
                return 1 if (isinstance)(value(_coconut_case_x_4), int) else 1.0  #322 (line in Coconut source)
        _coconut_case_item_1 = x  #323 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Tower, _coconut.typing.cast(Tower, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #323 (line in Coconut source)
        _coconut_case_item_2 = n  #323 (line in Coconut source)
        if _coconut.bool():  #323 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2)  #323 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, int)  #323 (line in Coconut source)
            _coconut_case_x_5 = _coconut_case_item_1  #323 (line in Coconut source)
            _coconut_case_n_2 = _coconut_case_item_2  #323 (line in Coconut source)
            if _coconut_case_n_2 > 0:  #323 (line in Coconut source)
                return _repeated(_coconut_case_x_5, _coconut_case_n_2)  #323 (line in Coconut source)
        _coconut_case_item_3 = x  #324 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Tower, _coconut.typing.cast(Tower, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #324 (line in Coconut source)
        _coconut_case_item_4 = n  #324 (line in Coconut source)
        if _coconut.bool():  #324 (line in Coconut source)
            _coconut_case_x_6 = _coconut_case_n_3 = _coconut_sentinel  #324 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_3)  #324 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, int)  #324 (line in Coconut source)
            return 1 / _repeated(_coconut_case_x_6, -_coconut_case_n_3)  #324 (line in Coconut source)
        _coconut_case_item_5 = x  #325 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Tower, _coconut.typing.cast(Tower, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #325 (line in Coconut source)
        if _coconut.bool():  #325 (line in Coconut source)
            _coconut_case_x_7 = _coconut_case_n_4 = _coconut_sentinel  #325 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_4)  #325 (line in Coconut source)
            if not (isinstance)(_coconut_case_n_4, ADNumber):  #325 (line in Coconut source)
                return _apply(f"power of {_coconut_case_n_4!r}", _coconut_complex_partial((_coconut.operator.pow), {1: _coconut_case_n_4}, 2, ()), (lambda x, y: _coconut_case_n_4 * y / x,), (_coconut_case_x_7,))  #326 (line in Coconut source)
        _coconut_case_x_8 = _coconut_case_n_5 = _coconut_sentinel  #327 (line in Coconut source)
        if not (isinstance)(_coconut_case_n_5, ADNumber):  #327 (line in Coconut source)
            return _apply(f"power of {_coconut_case_n_5!r}", _coconut_complex_partial((_coconut.operator.pow), {1: _coconut_case_n_5}, 2, ()), (lambda x, _: _coconut_case_n_5 * x**(_coconut_case_n_5 - 1),), (_coconut_case_x_8,))  #328 (line in Coconut source)
        b = _coconut_case_x_9 = _coconut_sentinel  #329 (line in Coconut source)
        if not (isinstance)(b, ADNumber):  #329 (line in Coconut source)
            return _apply(f"power from {b!r}", _coconut_partial((_coconut.operator.pow), b), (lambda _, y: _times_log(y, b),), (_coconut_case_x_9,))  #330 (line in Coconut source)
        _coconut_case_x_10 = _coconut_case_y_1 = _coconut_sentinel  #331 (line in Coconut source)
        return _apply(  #331 (line in Coconut source)
            "power", (_coconut.operator.pow), (lambda x, y, z: y * z / x, lambda x, _, z: _times_log(z, x)), (_coconut_case_x_10, _coconut_case_y_1))  #332 (line in Coconut source)


else:  #319 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'T.Any', "n": 'T.Any', "return": 'T.Any'})  #319 (line in Coconut source)
    def _power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #319 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #319 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #319 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #319 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #319 (line in Coconut source)
        if not _coconut_match_check_3:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #321 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #321 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #321 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_10  #321 (line in Coconut source)
                if not _coconut_match_kwargs:  #321 (line in Coconut source)
                    _coconut_match_check_3 = True  #321 (line in Coconut source)
            if _coconut_match_check_3:  #321 (line in Coconut source)
                x = _coconut_match_set_name_x  #321 (line in Coconut source)
                n = _coconut_match_set_name_n  #321 (line in Coconut source)
                if not (_is_number(x) and _is_number(n)):  #321 (line in Coconut source)

                    return NotImplemented  #321 (line in Coconut source)
                else:  #321 (line in Coconut source)
                    _coconut_match_check_3 = False  #321 (line in Coconut source)

        if not _coconut_match_check_3:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #322 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #322 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #322 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, int):  #322 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12  #322 (line in Coconut source)
                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                        _coconut_match_check_3 = True  #322 (line in Coconut source)
            if _coconut_match_check_3:  #322 (line in Coconut source)
                x = _coconut_match_set_name_x  #322 (line in Coconut source)
                n = _coconut_match_set_name_n  #322 (line in Coconut source)
                if n == 0:  #322 (line in Coconut source)

                    return 1 if (isinstance)(value(x), int) else 1.0  #322 (line in Coconut source)
                else:  #322 (line in Coconut source)
                    _coconut_match_check_3 = False  #322 (line in Coconut source)

        if not _coconut_match_check_3:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #323 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #323 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, Tower):  #323 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #323 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, int):  #323 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_14  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_3 = True  #323 (line in Coconut source)
            if _coconut_match_check_3:  #323 (line in Coconut source)
                x = _coconut_match_set_name_x  #323 (line in Coconut source)
                n = _coconut_match_set_name_n  #323 (line in Coconut source)
                if n > 0:  #323 (line in Coconut source)

                    return _coconut_tail_call_of(_repeated)(x, n)  #323 (line in Coconut source)
                else:  #323 (line in Coconut source)
                    _coconut_match_check_3 = False  #323 (line in Coconut source)

        if not _coconut_match_check_3:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #324 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #324 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #324 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, Tower):  #324 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #324 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, int):  #324 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_16  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_3 = True  #324 (line in Coconut source)
            if _coconut_match_check_3:  #324 (line in Coconut source)
                x = _coconut_match_set_name_x  #324 (line in Coconut source)
                n = _coconut_match_set_name_n  #324 (line in Coconut source)

                return 1 / _repeated(x, -n)  #324 (line in Coconut source)

        if not _coconut_match_check_3:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #325 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #325 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, Tower):  #325 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #325 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_18  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_3 = True  #325 (line in Coconut source)
            if _coconut_match_check_3:  #325 (line in Coconut source)
                x = _coconut_match_set_name_x  #325 (line in Coconut source)
                n = _coconut_match_set_name_n  #325 (line in Coconut source)
                if not (isinstance)(n, ADNumber):  #325 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(f"power of {n!r}", _coconut_complex_partial((_coconut.operator.pow), {1: n}, 2, ()), (lambda x, y: n * y / x,), (x,))  #326 (line in Coconut source)
                else:  #325 (line in Coconut source)
                    _coconut_match_check_3 = False  #325 (line in Coconut source)

        if not _coconut_match_check_3:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #327 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #327 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19  #327 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_20  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_3 = True  #327 (line in Coconut source)
            if _coconut_match_check_3:  #327 (line in Coconut source)
                x = _coconut_match_set_name_x  #327 (line in Coconut source)
                n = _coconut_match_set_name_n  #327 (line in Coconut source)
                if not (isinstance)(n, ADNumber):  #327 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(f"power of {n!r}", _coconut_complex_partial((_coconut.operator.pow), {1: n}, 2, ()), (lambda x, _: n * x**(n - 1),), (x,))  #328 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut_match_check_3 = False  #327 (line in Coconut source)

        if not _coconut_match_check_3:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #329 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #329 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_21  #329 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_3 = True  #329 (line in Coconut source)
            if _coconut_match_check_3:  #329 (line in Coconut source)
                b = _coconut_match_set_name_b  #329 (line in Coconut source)
                x = _coconut_match_set_name_x  #329 (line in Coconut source)
                if not (isinstance)(b, ADNumber):  #329 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(f"power from {b!r}", _coconut_partial((_coconut.operator.pow), b), (lambda _, y: _times_log(y, b),), (x,))  #330 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    _coconut_match_check_3 = False  #329 (line in Coconut source)

        if not _coconut_match_check_3:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #331 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #331 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #331 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_24  #331 (line in Coconut source)
                if not _coconut_match_kwargs:  #331 (line in Coconut source)
                    _coconut_match_check_3 = True  #331 (line in Coconut source)
            if _coconut_match_check_3:  #331 (line in Coconut source)
                x = _coconut_match_set_name_x  #331 (line in Coconut source)
                y = _coconut_match_set_name_y  #331 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(  #331 (line in Coconut source)
                    "power", (_coconut.operator.pow), (lambda x, y, z: y * z / x, lambda x, _, z: _times_log(z, x)), (x, y))  #332 (line in Coconut source)



        if _coconut_match_check_3 is False:  #319 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _power', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)




def _times_log(y: T.Any, x: T.Any) -> T.Any:  #336 (line in Coconut source)
    """y * log(x), which is 0 for a y of 0 even if x is 0, as in the derivative of 0 ** x."""  #337 (line in Coconut source)
    return y * log(x) if value(x) != 0 else 0 * y  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_log)  #336 (line in Coconut source)


if TYPE_CHECKING:  #341 (line in Coconut source)
    def _repeated(x: Tower, n: int) -> T.Any:  #341 (line in Coconut source)
        """x ** n, with only products, so that the derivatives of a polynomial of ints are ints."""  #341 (line in Coconut source)

        if n == 1:  #344 (line in Coconut source)
            return x  #344 (line in Coconut source)
        if n % 2 == 0:  #345 (line in Coconut source)
            _coconut_where_half_0 = _repeated(x, n // 2)  #346 (line in Coconut source)
            return _coconut_where_half_0 * _coconut_where_half_0  #345 (line in Coconut source)

        _coconut_where_half_1 = _repeated(x, n // 2)  #348 (line in Coconut source)


        return _coconut_where_half_1 * _coconut_where_half_1 * x  #347 (line in Coconut source)

else:  #341 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'Tower', "n": 'int', "return": 'T.Any'})  #341 (line in Coconut source)
    def _repeated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #341 (line in Coconut source)
        """x ** n, with only products, so that the derivatives of a polynomial of ints are ints."""  #341 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #341 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #341 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #341 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #341 (line in Coconut source)
        if not _coconut_match_check_4:  #344 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #344 (line in Coconut source)
                if _coconut_match_args[1] == 1:  #344 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_4 = True  #344 (line in Coconut source)
            if _coconut_match_check_4:  #344 (line in Coconut source)
                x = _coconut_match_set_name_x  #344 (line in Coconut source)

                return x  #344 (line in Coconut source)

        if not _coconut_match_check_4:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #345 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #345 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #345 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_26  #345 (line in Coconut source)
                if not _coconut_match_kwargs:  #345 (line in Coconut source)
                    _coconut_match_check_4 = True  #345 (line in Coconut source)
            if _coconut_match_check_4:  #345 (line in Coconut source)
                x = _coconut_match_set_name_x  #345 (line in Coconut source)
                n = _coconut_match_set_name_n  #345 (line in Coconut source)
                if n % 2 == 0:  #345 (line in Coconut source)

                    _coconut_where_half_0 = _repeated(x, n // 2)  #346 (line in Coconut source)
                    return _coconut_where_half_0 * _coconut_where_half_0  #345 (line in Coconut source)

                else:  #345 (line in Coconut source)
                    _coconut_match_check_4 = False  #345 (line in Coconut source)

        if not _coconut_match_check_4:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #347 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #347 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_28  #347 (line in Coconut source)
                if not _coconut_match_kwargs:  #347 (line in Coconut source)
                    _coconut_match_check_4 = True  #347 (line in Coconut source)
            if _coconut_match_check_4:  #347 (line in Coconut source)
                x = _coconut_match_set_name_x  #347 (line in Coconut source)
                n = _coconut_match_set_name_n  #347 (line in Coconut source)

                _coconut_where_half_1 = _repeated(x, n // 2)  #348 (line in Coconut source)


                return _coconut_where_half_1 * _coconut_where_half_1 * x  #347 (line in Coconut source)


        if _coconut_match_check_4 is False:  #341 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _repeated', _coconut_match_args, _coconut_match_kwargs)  #341 (line in Coconut source)




_levels = _itertools.count(1)  #351 (line in Coconut source)


def new_level() -> int:  #354 (line in Coconut source)
    """The level of a new call, which is higher than those of the calls that it's in."""  #355 (line in Coconut source)
    return next(_levels)  # NOQA (each call needs a number of its own)  #356 (line in Coconut source)


# Forward mode:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new_level)  #354 (line in Coconut source)


class Forward(ADNumber):  #362 (line in Coconut source)
    """A number together with its derivative, the tangent."""  #363 (line in Coconut source)

    def __init__(self, primal: T.Any, tangent: T.Any, level: int) -> None:  #365 (line in Coconut source)
        super().__init__(primal, level)  #366 (line in Coconut source)
        self.tangent = tangent  # NOQA (setting the fields of a new object)  #367 (line in Coconut source)


    def _derived(self, y: T.Any, terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Forward:  #369 (line in Coconut source)
        return Forward(  #370 (line in Coconut source)
            y, reduce((_coconut.operator.add), [partial * x.tangent for x, partial in terms]), self.level)  #371 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #370 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #370 (line in Coconut source)

if TYPE_CHECKING:  #375 (line in Coconut source)
    def split(level: int, y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #375 (line in Coconut source)
        """
    The value and the derivative of the result of a function that was given
    Forwards of a level: something else is a constant.
    """  #375 (line in Coconut source)

        _coconut_case_item_6 = y  #381 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Forward, _coconut.typing.cast(Forward, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #381 (line in Coconut source)
        if _coconut.bool():  #381 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_5)  #381 (line in Coconut source)
            _coconut_case_y_2 = _coconut_case_item_6  #381 (line in Coconut source)
            if _coconut_case_y_2.level == level:  #381 (line in Coconut source)
                return (_coconut_case_y_2.primal, _coconut_case_y_2.tangent)  #381 (line in Coconut source)
        return (y, 0 * y)  #382 (line in Coconut source)


# Reverse mode:


else:  #375 (line in Coconut source)
    @_coconut_match_params('0 level, y', {"level": 'int', "y": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #375 (line in Coconut source)
    def split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)
        """
    The value and the derivative of the result of a function that was given
    Forwards of a level: something else is a constant.
    """  #375 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #375 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #375 (line in Coconut source)
        if not _coconut_match_check_5:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #381 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #381 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #381 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_29  #381 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, Forward):  #381 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_30  #381 (line in Coconut source)
                    if not _coconut_match_kwargs:  #381 (line in Coconut source)
                        _coconut_match_check_5 = True  #381 (line in Coconut source)
            if _coconut_match_check_5:  #381 (line in Coconut source)
                level = _coconut_match_set_name_level  #381 (line in Coconut source)
                y = _coconut_match_set_name_y  #381 (line in Coconut source)
                if y.level == level:  #381 (line in Coconut source)

                    return (y.primal, y.tangent)  #381 (line in Coconut source)
                else:  #381 (line in Coconut source)
                    _coconut_match_check_5 = False  #381 (line in Coconut source)

        if not _coconut_match_check_5:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #382 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #382 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_31  #382 (line in Coconut source)
                if not _coconut_match_kwargs:  #382 (line in Coconut source)
                    _coconut_match_check_5 = True  #382 (line in Coconut source)
            if _coconut_match_check_5:  #382 (line in Coconut source)
                y = _coconut_match_set_name_y  #382 (line in Coconut source)

                return (y, 0 * y)  #382 (line in Coconut source)






        if _coconut_match_check_5 is False:  #375 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def split', _coconut_match_args, _coconut_match_kwargs)  #375 (line in Coconut source)




class Reverse(ADNumber):  #388 (line in Coconut source)
    """
    A place on a tape: the list of what each number was computed from, as
    (place, derivative by it) pairs.
    """  #392 (line in Coconut source)

    def __init__(  #394 (line in Coconut source)
        self,  #395 (line in Coconut source)
        primal: T.Any,  #396 (line in Coconut source)
        tape: T.List[T.List[(_coconut.typing.Tuple[int, T.Any])]],  #397 (line in Coconut source)
        place: int,  #398 (line in Coconut source)
        level: int  #399 (line in Coconut source)
        ) -> None:  #400 (line in Coconut source)
        super().__init__(primal, level)  #401 (line in Coconut source)
        self.tape = tape  # NOQA (setting the fields of a new object)  #402 (line in Coconut source)
        self.place = place  # NOQA (setting the fields of a new object)  #403 (line in Coconut source)


    def _derived(self, y: T.Any, terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Reverse:  #405 (line in Coconut source)
        place = len(self.tape)  #406 (line in Coconut source)
        self.tape.append([(x.place, partial) for x, partial in terms])  # NOQA (the tape is what records the computation)  #407 (line in Coconut source)
        return Reverse(y, self.tape, place, self.level)  #408 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #408 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #408 (line in Coconut source)

def variables(xs: T.List[T.Any]) -> (_coconut.typing.Tuple[int, T.List[Reverse]]):  #411 (line in Coconut source)
    """The level of a new tape, and a variable on it for each number."""  #412 (line in Coconut source)
    _coconut_where_level_0 = new_level()  #414 (line in Coconut source)
    _coconut_where_tape_0: T.List[T.List[(_coconut.typing.Tuple[int, T.Any])]] = [[] for _ in xs]  #415 (line in Coconut source)


    return (_coconut_where_level_0, [Reverse(x, _coconut_where_tape_0, i, _coconut_where_level_0) for i, x in enumerate(xs)])  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(variables)  #411 (line in Coconut source)


if TYPE_CHECKING:  #418 (line in Coconut source)
    def sensitivities(level: int, xs: T.List[T.Any], y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #418 (line in Coconut source)
        """
    The value of the result of a function that was given the variables of a tape,
    and its derivative by each of them.
    """  #418 (line in Coconut source)

        _coconut_case_item_7 = y  #424 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Reverse, _coconut.typing.cast(Reverse, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #424 (line in Coconut source)
        if _coconut.bool():  #424 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_6)  #424 (line in Coconut source)
            _coconut_case_y_3 = _coconut_case_item_7  #424 (line in Coconut source)
            if _coconut_case_y_3.level == level:  #424 (line in Coconut source)
                totals: T.List[T.Any] = [None,] * _coconut_case_y_3.place + [1,]  #425 (line in Coconut source)

                def contribute(i: int) -> None:  #427 (line in Coconut source)
                    if totals[i] is not None:  #428 (line in Coconut source)
                        consume(  #429 (line in Coconut source)
                            (_add_to(totals, j, totals[i] * partial) for j, partial in _coconut_case_y_3.tape[i]))  #430 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(contribute, None, lambda: {"int": lambda: int})  #427 (line in Coconut source)


                consume(map(contribute, range(_coconut_case_y_3.place, len(xs) - 1, -1)))  #433 (line in Coconut source)
                return (  #434 (line in Coconut source)
                    _coconut_case_y_3.primal, [  #435 (line in Coconut source)
                        _zero_or(totals[i] if i < len(totals) else None) * _one(x)  #437 (line in Coconut source)
                        for i, x in enumerate(xs)])  #438 (line in Coconut source)
        return (y, [0 * x for x in xs])  #441 (line in Coconut source)


else:  #418 (line in Coconut source)
    @_coconut_match_params('0 level, xs, y', {"level": 'int', "xs": 'T.List[T.Any]', "y": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.List[T.Any]])'})  #418 (line in Coconut source)
    def sensitivities(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #418 (line in Coconut source)
        """
    The value of the result of a function that was given the variables of a tape,
    and its derivative by each of them.
    """  #418 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #418 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #418 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #418 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #418 (line in Coconut source)
        if not _coconut_match_check_6:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #424 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #424 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #424 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #424 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_32  #424 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_33  #424 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, Reverse):  #424 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_34  #424 (line in Coconut source)
                    if not _coconut_match_kwargs:  #424 (line in Coconut source)
                        _coconut_match_check_6 = True  #424 (line in Coconut source)
            if _coconut_match_check_6:  #424 (line in Coconut source)
                level = _coconut_match_set_name_level  #424 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #424 (line in Coconut source)
                y = _coconut_match_set_name_y  #424 (line in Coconut source)
                if y.level == level:  #424 (line in Coconut source)

                    totals: T.List[T.Any] = [None,] * y.place + [1,]  #425 (line in Coconut source)

                    def contribute(i: int) -> None:  #427 (line in Coconut source)
                        if totals[i] is not None:  #428 (line in Coconut source)
                            consume(  #429 (line in Coconut source)
                                (_add_to(totals, j, totals[i] * partial) for j, partial in y.tape[i]))  #430 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(contribute, None, lambda: {"int": lambda: int})  #427 (line in Coconut source)


                    consume(map(contribute, range(y.place, len(xs) - 1, -1)))  #433 (line in Coconut source)
                    return (y.primal, [  #435 (line in Coconut source)
                            _zero_or(totals[i] if i < len(totals) else None) * _one(x)  #437 (line in Coconut source)
                            for i, x in enumerate(xs)])  #438 (line in Coconut source)
                else:  #424 (line in Coconut source)
                    _coconut_match_check_6 = False  #424 (line in Coconut source)

        if not _coconut_match_check_6:  #441 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #441 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #441 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #441 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #441 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_35  #441 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_36  #441 (line in Coconut source)
                if not _coconut_match_kwargs:  #441 (line in Coconut source)
                    _coconut_match_check_6 = True  #441 (line in Coconut source)
            if _coconut_match_check_6:  #441 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #441 (line in Coconut source)
                y = _coconut_match_set_name_y  #441 (line in Coconut source)

                return (y, [0 * x for x in xs])  #441 (line in Coconut source)



        if _coconut_match_check_6 is False:  #418 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sensitivities', _coconut_match_args, _coconut_match_kwargs)  #418 (line in Coconut source)




def _add_to(totals: T.List[T.Any], i: int, x: T.Any) -> None:  #444 (line in Coconut source)
    totals[i] = x if totals[i] is None else totals[i] + x  # NOQA (going backwards through a tape is for doing this quickly)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_to)  #444 (line in Coconut source)


def _zero_or(total: T.Any) -> T.Any:  #448 (line in Coconut source)
    return (0 if total is None else total)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zero_or)  #448 (line in Coconut source)


def _one(x: T.Any) -> T.Any:  #451 (line in Coconut source)
    """1, as the type of number that x is, so that derivatives by a float are floats."""  #452 (line in Coconut source)
    return 1.0 if (isinstance)(value(x), float) else 1  #453 (line in Coconut source)


# Towers of derivatives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #451 (line in Coconut source)


class _Entry():  #459 (line in Coconut source)
    """
    The derivatives of one number on a tape of towers: those that are known,
    and the (derivative by, number) pairs that the next ones come from.
    """  #463 (line in Coconut source)

    def __init__(self, known: T.List[T.Any]) -> None:  #465 (line in Coconut source)
        self.known = known  # NOQA (setting the fields of a new object)  #466 (line in Coconut source)
        self.terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = []  # NOQA (setting the fields of a new object)  #467 (line in Coconut source)
        self.degree: float = _math.inf  # NOQA (setting the fields of a new object)  #468 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (setting the fields of a new object)  #468 (line in Coconut source)

class _TowerTape():  #471 (line in Coconut source)
    """The numbers of a computation, in order, and the ones that are functions of one other, by which they are."""  #472 (line in Coconut source)

    def __init__(self) -> None:  #474 (line in Coconut source)
        self.entries: T.List[_Entry] = []  # NOQA (setting the fields of a new object)  #475 (line in Coconut source)
        self.functions: T.Dict[(_coconut.typing.Tuple[str, int]), Tower] = {}  # NOQA (setting the fields of a new object)  #476 (line in Coconut source)
        self.order = 0  # NOQA (setting the fields of a new object)  #477 (line in Coconut source)


    def add(self, entry: _Entry) -> int:  #479 (line in Coconut source)
        self.entries.append(entry)  # NOQA (the tape is what records the computation)  #480 (line in Coconut source)
        return len(self.entries) - 1  #481 (line in Coconut source)


    def extend(self, order: int) -> None:  #483 (line in Coconut source)
        """
        Finds derivatives up to an order, one order at a time for everything
        on the tape, since one of an order only needs the lower orders of what
        comes after it on the tape.
        """  #488 (line in Coconut source)
        consume(map(self._extend_to, range(self.order + 1, order + 1)))  #489 (line in Coconut source)


    def _extend_to(self, order: int) -> None:  #491 (line in Coconut source)
        consume(map(_coconut_partial(self._next_of, order), self.entries))  #492 (line in Coconut source)
        self.order = order  # NOQA (remembering what's been worked out)  #493 (line in Coconut source)


    def _next_of(self, order: int, entry: _Entry) -> None:  #495 (line in Coconut source)
        if entry.terms:  #496 (line in Coconut source)
            entry.known.append(self._next(order, entry.terms))  # NOQA (remembering what's been worked out)  #497 (line in Coconut source)
        elif order >= len(entry.known):  #498 (line in Coconut source)
            entry.known.append(0)  # NOQA (remembering what's been worked out)  #499 (line in Coconut source)


    def _next(self, n: int, terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #501 (line in Coconut source)
        """The nth derivative of y, where y' is the sum of p * x' for each (p, x): by Leibniz's rule."""  #502 (line in Coconut source)
        return reduce((_coconut.operator.add), [  #503 (line in Coconut source)
            _math.comb(n - 1, k) * self._at(p, k) * self._at(x, n - k)  #504 (line in Coconut source)
            for p, x in terms for k in range(n) if k == 0 or self.degree(p) >= k])  #505 (line in Coconut source)


    def degree(self, x: T.Any) -> float:  #508 (line in Coconut source)
        """The highest order of derivative of a number that isn't known to be 0."""  #509 (line in Coconut source)
        return x.entry.degree if (isinstance)(x, Tower) and x.tape is self else 0  #510 (line in Coconut source)


    def _at(self, x: T.Any, order: int) -> T.Any:  #512 (line in Coconut source)
        """A derivative of a number that's on the tape, or of a constant."""  #513 (line in Coconut source)
        return (self.entries[x.place].known[order]  #515 (line in Coconut source)
            if (isinstance)(x, Tower) and x.tape is self  #516 (line in Coconut source)
            else x  #517 (line in Coconut source)
            if order == 0  #518 (line in Coconut source)
            else 0)  #519 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #514 (line in Coconut source)

class Tower(ADNumber):  #523 (line in Coconut source)
    """A number together with all of its derivatives, which are kept on a tape."""  #524 (line in Coconut source)

    def __init__(self, primal: T.Any, tape: _TowerTape, place: int, level: int) -> None:  #526 (line in Coconut source)
        super().__init__(primal, level)  #527 (line in Coconut source)
        self.tape = tape  # NOQA (setting the fields of a new object)  #528 (line in Coconut source)
        self.place = place  # NOQA (setting the fields of a new object)  #529 (line in Coconut source)


    @property  #531 (line in Coconut source)
    def entry(self) -> _Entry:  #532 (line in Coconut source)
        return self.tape.entries[self.place]  #532 (line in Coconut source)


    def _lifted(  #534 (line in Coconut source)
        self,  #535 (line in Coconut source)
        name: str,  #536 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any],  #537 (line in Coconut source)
        partials: Partials,  #538 (line in Coconut source)
        args: T.Tuple[T.Any, ...]  #539 (line in Coconut source)
        ) -> T.Any:  #540 (line in Coconut source)
        key = (name, self.place)  #541 (line in Coconut source)
        if len(args) == 1 and key in self.tape.functions:  #542 (line in Coconut source)
            return self.tape.functions[key]  #543 (line in Coconut source)
        y = func(*[_value(self.level, x) for x in args])  #544 (line in Coconut source)
        entry = _Entry([y,])  #545 (line in Coconut source)
        tower = Tower(y, self.tape, self.tape.add(entry), self.level)  #546 (line in Coconut source)
        if len(args) == 1:  #547 (line in Coconut source)
            # the derivative of sin(x) is cos(x), whose own is -sin(x), which has to be this one
            self.tape.functions[key] = tower  # NOQA (remembering what's been worked out)  #549 (line in Coconut source)
        by_each = _by_quotient_of_towers if name == "div" else partials  #550 (line in Coconut source)
        entry.terms = [(partial(*args, tower), x) for x, partial in zip(args, by_each) if _is_active(self.level, x)]  # NOQA (a derivative can be in terms of the number itself)  #551 (line in Coconut source)
        entry.degree = max((self.tape.degree(p) + self.tape.degree(x) for p, x in entry.terms))  # NOQA (as above)  #554 (line in Coconut source)
        return tower  #555 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #555 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #555 (line in Coconut source)

def towers(xss: T.List[T.List[T.Any]]) -> (_coconut.typing.Tuple[int, T.List[T.Any]]):  #558 (line in Coconut source)
    """The level of a new tape, and a variable on it for each number's derivatives (itself, then its first, ...)."""  #559 (line in Coconut source)
    level = new_level()  #560 (line in Coconut source)
    tape = _TowerTape()  #561 (line in Coconut source)

    def variable(xs: T.List[T.Any]) -> Tower:  #563 (line in Coconut source)
        entry = _Entry(list(xs))  #564 (line in Coconut source)
        entry.degree = len(xs) - 1  # NOQA (setting the fields of a new object)  #565 (line in Coconut source)
        return Tower(xs[0], tape, tape.add(entry), level)  #566 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(variable, None, lambda: {"T": lambda: T, "Tower": lambda: Tower})  #563 (line in Coconut source)


    return (level, list(map(variable, xss)))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(towers)  #558 (line in Coconut source)


if TYPE_CHECKING:  #571 (line in Coconut source)
    def derivatives(level: int, y: T.Any) -> _coconut.typing.Iterable[T.Any]:  #571 (line in Coconut source)
        """All of the derivatives of a Tower, starting with its value (or just that for a constant); there may be no end to them."""  #571 (line in Coconut source)

        _coconut_case_item_8 = y  #574 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Tower, _coconut.typing.cast(Tower, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #574 (line in Coconut source)
        if _coconut.bool():  #574 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_8, _coconut_case_instance_7)  #574 (line in Coconut source)
            _coconut_case_y_4 = _coconut_case_item_8  #574 (line in Coconut source)
            if _coconut_case_y_4.level == level:  #574 (line in Coconut source)
                def derivative(n: int) -> T.Any:  #575 (line in Coconut source)
                    _coconut_case_y_4.tape.extend(n)  #576 (line in Coconut source)
                    return _coconut_case_y_4.entry.known[n]  #577 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivative, None, lambda: {"int": lambda: int, "T": lambda: T})  #575 (line in Coconut source)


                return map(  #579 (line in Coconut source)
                    derivative,  #580 (line in Coconut source)
                    count() if _coconut_case_y_4.entry.degree == _math.inf else range(int(_coconut_case_y_4.entry.degree) + 1))  #581 (line in Coconut source)
        return [y,]  #583 (line in Coconut source)


else:  #571 (line in Coconut source)
    @_coconut_match_params('0 level, y', {"level": 'int', "y": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #571 (line in Coconut source)
    def derivatives(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #571 (line in Coconut source)
        """All of the derivatives of a Tower, starting with its value (or just that for a constant); there may be no end to them."""  #571 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #571 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #571 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #571 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #571 (line in Coconut source)
        if not _coconut_match_check_7:  #574 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #574 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #574 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #574 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #574 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_37  #574 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, Tower):  #574 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_38  #574 (line in Coconut source)
                    if not _coconut_match_kwargs:  #574 (line in Coconut source)
                        _coconut_match_check_7 = True  #574 (line in Coconut source)
            if _coconut_match_check_7:  #574 (line in Coconut source)
                level = _coconut_match_set_name_level  #574 (line in Coconut source)
                y = _coconut_match_set_name_y  #574 (line in Coconut source)
                if y.level == level:  #574 (line in Coconut source)

                    def derivative(n: int) -> T.Any:  #575 (line in Coconut source)
                        y.tape.extend(n)  #576 (line in Coconut source)
                        return y.entry.known[n]  #577 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivative, None, lambda: {"int": lambda: int, "T": lambda: T})  #575 (line in Coconut source)


                    return map(  #579 (line in Coconut source)
                        derivative,  #580 (line in Coconut source)
                        count() if y.entry.degree == _math.inf else range(int(y.entry.degree) + 1))  #581 (line in Coconut source)
                else:  #574 (line in Coconut source)
                    _coconut_match_check_7 = False  #574 (line in Coconut source)

        if not _coconut_match_check_7:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #583 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #583 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_39  #583 (line in Coconut source)
                if not _coconut_match_kwargs:  #583 (line in Coconut source)
                    _coconut_match_check_7 = True  #583 (line in Coconut source)
            if _coconut_match_check_7:  #583 (line in Coconut source)
                y = _coconut_match_set_name_y  #583 (line in Coconut source)

                return [y,]  #583 (line in Coconut source)



        if _coconut_match_check_7 is False:  #571 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def derivatives', _coconut_match_args, _coconut_match_kwargs)  #571 (line in Coconut source)




__all__ = [  #586 (line in Coconut source)
    "ADNumber",  #587 (line in Coconut source)
    "Forward",  #588 (line in Coconut source)
    "Reverse",  #589 (line in Coconut source)
    "Tower",  #590 (line in Coconut source)
    "value",  #591 (line in Coconut source)
    "new_level",  #592 (line in Coconut source)
    "split",  #593 (line in Coconut source)
    "variables",  #594 (line in Coconut source)
    "sensitivities",  #595 (line in Coconut source)
    "towers",  #596 (line in Coconut source)
    "derivatives"]  #597 (line in Coconut source)
