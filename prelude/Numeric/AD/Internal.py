#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd610d4e1

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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

    #: whether the value can be something other than a number, such as a vector
    holds_anything = False  #88 (line in Coconut source)

    def __init__(self, primal: T.Any, level: int) -> None:  #90 (line in Coconut source)
        self.primal = primal  # NOQA (setting the fields of a new object)  #91 (line in Coconut source)
        self.level = level  # NOQA (setting the fields of a new object)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def _lifted(  #94 (line in Coconut source)
        self,  #95 (line in Coconut source)
        name: str,  #96 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any],  #97 (line in Coconut source)
        partials: Partials,  #98 (line in Coconut source)
        args: T.Tuple[T.Any, ...]  #99 (line in Coconut source)
        ) -> T.Any:  #100 (line in Coconut source)
        """The result of func(*args), where this is one of the args."""  #101 (line in Coconut source)
        _coconut_where_values_0 = tuple((_value(self.level, x) for x in args))  #110 (line in Coconut source)
        _coconut_where_y_0 = func(*_coconut_where_values_0)  #111 (line in Coconut source)

        return _coconut_tail_call_of(self._derived)(  #102 (line in Coconut source)
            _coconut_where_y_0, [  #103 (line in Coconut source)
                (x, partial(*_coconut_where_values_0, _coconut_where_y_0))  #105 (line in Coconut source)
                for x, partial in zip(args, partials)  #106 (line in Coconut source)
                if _is_active(self.level, x)])  #107 (line in Coconut source)


    def _derived(self, y: T.Any, terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #113 (line in Coconut source)
        """The number of value y, given the numbers it's computed from and its derivative by each."""  #114 (line in Coconut source)
        raise NotImplementedError(type(self).__name__ + "._derived")  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #117 (line in Coconut source)
            "add", (_coconut.operator.add), (const(1), const(1)), self, other)  #118 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #121 (line in Coconut source)
        return _coconut_tail_call_of(self.__add__)(other)  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #123 (line in Coconut source)
            "sub", (_coconut_minus), (const(1), const(-1)), self, other)  #124 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #127 (line in Coconut source)
            "sub", (_coconut_minus), (const(1), const(-1)), other, self)  #128 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #131 (line in Coconut source)
            "mul", (_coconut.operator.mul), _by_product, self, other)  #132 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #135 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #135 (line in Coconut source)
            "mul", (_coconut.operator.mul), _by_product, other, self)  #136 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #139 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #139 (line in Coconut source)
            "div", (_coconut.operator.truediv), _by_quotient, self, other)  #140 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #143 (line in Coconut source)
        return _coconut_tail_call_of(_binary)(  #143 (line in Coconut source)
            "div", (_coconut.operator.truediv), _by_quotient, other, self)  #144 (line in Coconut source)


    @_coconut_tco  #147 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Any:  #147 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, other)  #147 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Any:  #149 (line in Coconut source)
        return _coconut_tail_call_of(_power)(other, self)  #149 (line in Coconut source)


    @_coconut_tco  #151 (line in Coconut source)
    def __atan2__(self, x: T.Any) -> T.Any:  #151 (line in Coconut source)
        return _coconut_tail_call_of(_binary)("atan2", atan2, _by_atan2, self, x)  #151 (line in Coconut source)


    @_coconut_tco  #153 (line in Coconut source)
    def __ratan2__(self, y: T.Any) -> T.Any:  #153 (line in Coconut source)
        return _coconut_tail_call_of(_binary)("atan2", atan2, _by_atan2, y, self)  #153 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def __neg__(self) -> T.Any:  #155 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("neg", self)  #155 (line in Coconut source)


    def __pos__(self) -> T.Any:  #157 (line in Coconut source)
        return self  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __abs__(self) -> T.Any:  #159 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("abs", self)  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __signum__(self) -> T.Any:  #161 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("signum", self)  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __exp__(self) -> T.Any:  #163 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("exp", self)  #163 (line in Coconut source)


    @_coconut_tco  #165 (line in Coconut source)
    def __expm1__(self) -> T.Any:  #165 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("expm1", self)  #165 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def __log__(self) -> T.Any:  #167 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("log", self)  #167 (line in Coconut source)


    @_coconut_tco  #169 (line in Coconut source)
    def __log1p__(self) -> T.Any:  #169 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("log1p", self)  #169 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def __sqrt__(self) -> T.Any:  #171 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("sqrt", self)  #171 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def __sin__(self) -> T.Any:  #173 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("sin", self)  #173 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def __cos__(self) -> T.Any:  #175 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("cos", self)  #175 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def __tan__(self) -> T.Any:  #177 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("tan", self)  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __asin__(self) -> T.Any:  #179 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("asin", self)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __acos__(self) -> T.Any:  #181 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("acos", self)  #181 (line in Coconut source)


    @_coconut_tco  #183 (line in Coconut source)
    def __atan__(self) -> T.Any:  #183 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("atan", self)  #183 (line in Coconut source)


    @_coconut_tco  #185 (line in Coconut source)
    def __sinh__(self) -> T.Any:  #185 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("sinh", self)  #185 (line in Coconut source)


    @_coconut_tco  #187 (line in Coconut source)
    def __cosh__(self) -> T.Any:  #187 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("cosh", self)  #187 (line in Coconut source)


    @_coconut_tco  #189 (line in Coconut source)
    def __tanh__(self) -> T.Any:  #189 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("tanh", self)  #189 (line in Coconut source)


    @_coconut_tco  #191 (line in Coconut source)
    def __asinh__(self) -> T.Any:  #191 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("asinh", self)  #191 (line in Coconut source)


    @_coconut_tco  #193 (line in Coconut source)
    def __acosh__(self) -> T.Any:  #193 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("acosh", self)  #193 (line in Coconut source)


    @_coconut_tco  #195 (line in Coconut source)
    def __atanh__(self) -> T.Any:  #195 (line in Coconut source)
        return _coconut_tail_call_of(_unary)("atanh", self)  #195 (line in Coconut source)

    # What only depends on the value, since its derivative is 0 or it isn't a number:


    def __isNaN__(self) -> bool:  #199 (line in Coconut source)
        _coconut_where_x_0 = value(self)  #200 (line in Coconut source)

        return (_coconut_where_x_0 != _coconut_where_x_0)  #199 (line in Coconut source)


    @_coconut_tco  #202 (line in Coconut source)
    def __isInfinite__(self) -> bool:  #202 (line in Coconut source)
        return _coconut_tail_call_of(_math.isinf)(value(self))  #202 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #204 (line in Coconut source)
        return value(self) == value(other)  #204 (line in Coconut source)


    def __hash__(self) -> int:  #206 (line in Coconut source)
        return hash(value(self))  #206 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #208 (line in Coconut source)
        return value(self) < value(other)  #208 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #210 (line in Coconut source)
        return value(self) <= value(other)  #210 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #212 (line in Coconut source)
        return value(self) > value(other)  #212 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #214 (line in Coconut source)
        return value(self) >= value(other)  #214 (line in Coconut source)


    def __bool__(self) -> bool:  #216 (line in Coconut source)
        return bool(value(self))  #216 (line in Coconut source)


    def __int__(self) -> int:  #218 (line in Coconut source)
        return int(value(self))  #218 (line in Coconut source)


    def __trunc__(self) -> int:  #220 (line in Coconut source)
        return int(value(self))  #220 (line in Coconut source)


    @_coconut_tco  #222 (line in Coconut source)
    def __floor__(self) -> int:  #222 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(value(self))  #222 (line in Coconut source)


    @_coconut_tco  #224 (line in Coconut source)
    def __ceil__(self) -> int:  #224 (line in Coconut source)
        return _coconut_tail_call_of(_math.ceil)(value(self))  #224 (line in Coconut source)


    def __round__(self, ndigits: _coconut.typing.Optional[int]=None) -> T.Any:  #226 (line in Coconut source)
        return round(value(self), ndigits)  #226 (line in Coconut source)


    def __floordiv__(self, other: T.Any) -> T.Any:  #228 (line in Coconut source)
        return value(self) // value(other)  #228 (line in Coconut source)


    def __rfloordiv__(self, other: T.Any) -> T.Any:  #230 (line in Coconut source)
        return value(other) // value(self)  #230 (line in Coconut source)


    def __mod__(self, other: T.Any) -> T.Any:  #232 (line in Coconut source)
        return self - other * self.__floordiv__(other)  #232 (line in Coconut source)


    def __rmod__(self, other: T.Any) -> T.Any:  #234 (line in Coconut source)
        return other - self * self.__rfloordiv__(other)  #234 (line in Coconut source)


    def __repr__(self) -> str:  #236 (line in Coconut source)
        return repr(value(self))  #236 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #236 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #236 (line in Coconut source)

_by_product: Partials = (lambda x, y, xy: y, lambda x, y, xy: x)  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)
_by_quotient: Partials = (lambda x, y, q: 1 / y, lambda x, y, q: -q / y)  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)
_by_quotient_of_towers: Partials = (  #241 (line in Coconut source)
    lambda x, y, q: _reciprocal(y), lambda x, y, q: -q * _reciprocal(y))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)
_by_atan2: Partials = (  #244 (line in Coconut source)
    lambda y, x, angle: x / (x * x + y * y), lambda y, x, angle: -y / (x * x + y * y))  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def value(x: T.Any) -> T.Any:  #249 (line in Coconut source)
        """
    The plain number that a number that works out derivatives is, without any
    of the derivatives.
    """  #249 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(ADNumber, _coconut.typing.cast(ADNumber, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #255 (line in Coconut source)
            _coconut_case_x_0 = x  #255 (line in Coconut source)
            return value(_coconut_case_x_0.primal)  #255 (line in Coconut source)
        return x  #256 (line in Coconut source)


else:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #249 (line in Coconut source)
    def value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """
    The plain number that a number that works out derivatives is, without any
    of the derivatives.
    """  #249 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #249 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #249 (line in Coconut source)
        while True:  #249 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #249 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #249 (line in Coconut source)
            if not _coconut_match_check_0:  #255 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #255 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #255 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_0, ADNumber):  #255 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_0 = True  #255 (line in Coconut source)
                if _coconut_match_check_0:  #255 (line in Coconut source)
                    x = _coconut_match_set_name_x  #255 (line in Coconut source)

                    try:  #255 (line in Coconut source)
                        _coconut_tre_check_0 = value is _coconut_recursive_func_0  #255 (line in Coconut source)
                    except _coconut.NameError:  #255 (line in Coconut source)
                        _coconut_tre_check_0 = False  #255 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #255 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.primal)  #255 (line in Coconut source)
                        continue  #255 (line in Coconut source)
                    else:  #255 (line in Coconut source)
                        return _coconut_tail_call_of(value)(x.primal)  #255 (line in Coconut source)


            if not _coconut_match_check_0:  #256 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #256 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #256 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_0 = True  #256 (line in Coconut source)
                if _coconut_match_check_0:  #256 (line in Coconut source)
                    x = _coconut_match_set_name_x  #256 (line in Coconut source)

                    return x  #256 (line in Coconut source)



            if _coconut_match_check_0 is False:  #249 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def value', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
            return None  #249 (line in Coconut source)

    _coconut_recursive_func_0 = value  #249 (line in Coconut source)



def _is_active(level: int, x: T.Any) -> bool:  #259 (line in Coconut source)
    """Whether x is one of the numbers of a call, rather than a constant in it."""  #260 (line in Coconut source)
    return (_coconut.isinstance)(x, ADNumber) and x.level == level  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_active)  #259 (line in Coconut source)


def _value(level: int, x: T.Any) -> T.Any:  #264 (line in Coconut source)
    return x.primal if _is_active(level, x) else x  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #264 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _apply(  #268 (line in Coconut source)
    name: str,  #269 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #270 (line in Coconut source)
    partials: Partials,  #271 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #272 (line in Coconut source)
    ) -> T.Any:  #273 (line in Coconut source)
    """func(*args), as a number of the innermost call that has any of the args."""  #274 (line in Coconut source)
    _coconut_where_innermost_0 = reduce(  #276 (line in Coconut source)
        lambda x, y: y if y.level > x.level else x,  #277 (line in Coconut source)
        filter(_coconut_complex_partial((isinstance), {1: ADNumber}, 2, ()), args))  #278 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_innermost_0._lifted)(name, func, partials, args)  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply)  #268 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _unary(name: str, x: ADNumber) -> T.Any:  #282 (line in Coconut source)
    _coconut_where_func_0, _coconut_where_derivative_0 = _derivatives[name]  #284 (line in Coconut source)


    return _coconut_tail_call_of(_apply)(name, _coconut_where_func_0, (_coconut_where_derivative_0,), (x,))  #283 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unary)  #282 (line in Coconut source)


if TYPE_CHECKING:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    def _binary(name: str, func: _coconut.typing.Callable[..., T.Any], partials: Partials, x: T.Any, y: T.Any) -> T.Any:  #287 (line in Coconut source)

        _coconut_case_x_1 = x  #295 (line in Coconut source)
        _coconut_case_y_0 = y  #295 (line in Coconut source)
        if (_is_number(_coconut_case_x_1) and _is_number(_coconut_case_y_0)) or _holds_anything(_coconut_case_x_1) or _holds_anything(_coconut_case_y_0):  #301 (line in Coconut source)
            return _apply(name, func, partials, (_coconut_case_x_1, _coconut_case_y_0))  #302 (line in Coconut source)
        return NotImplemented  #303 (line in Coconut source)


else:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    @_coconut_match_params('0 name, func, partials, x, y', {"name": 'str', "func": '_coconut.typing.Callable[..., T.Any]', "partials": 'Partials', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #287 (line in Coconut source)
    def _binary(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #287 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #287 (line in Coconut source)
        if not _coconut_match_check_1:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("y" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #295 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #295 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #295 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #295 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("y")  #295 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2  #295 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #295 (line in Coconut source)
                _coconut_match_set_name_partials = _coconut_match_temp_4  #295 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #295 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_1 = True  #295 (line in Coconut source)
            if _coconut_match_check_1:  #295 (line in Coconut source)
                name = _coconut_match_set_name_name  #295 (line in Coconut source)
                func = _coconut_match_set_name_func  #295 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #295 (line in Coconut source)
                x = _coconut_match_set_name_x  #295 (line in Coconut source)
                y = _coconut_match_set_name_y  #295 (line in Coconut source)
                if (_is_number(x) and _is_number(y)) or _holds_anything(x) or _holds_anything(y):  #301 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(name, func, partials, (x, y))  #302 (line in Coconut source)
                else:  #301 (line in Coconut source)
                    _coconut_match_check_1 = False  #295 (line in Coconut source)

        if not _coconut_match_check_1:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 5:  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_1 = True  #303 (line in Coconut source)
            if _coconut_match_check_1:  #303 (line in Coconut source)

                return NotImplemented  #303 (line in Coconut source)



        if _coconut_match_check_1 is False:  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _binary', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)




if TYPE_CHECKING:  #306 (line in Coconut source)
    @_coconut_tco  #306 (line in Coconut source)
    def _reciprocal(x: T.Any) -> T.Any:  #306 (line in Coconut source)
        """
    1 / x, whose derivative is only made of products: the derivative of a
    quotient has a quotient in it, so a tower of them would go on forever.
    """  #306 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(ADNumber, _coconut.typing.cast(ADNumber, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #312 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #312 (line in Coconut source)
            _coconut_case_x_2 = x  #312 (line in Coconut source)
            return _apply(  #312 (line in Coconut source)
                "reciprocal", (_coconut_left_section(_coconut.operator.truediv, 1)), (lambda _, r: -r * r,), (_coconut_case_x_2,))  #313 (line in Coconut source)
        return 1 / x  #315 (line in Coconut source)


else:  #306 (line in Coconut source)
    @_coconut_tco  #306 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #306 (line in Coconut source)
    def _reciprocal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #306 (line in Coconut source)
        """
    1 / x, whose derivative is only made of products: the derivative of a
    quotient has a quotient in it, so a tower of them would go on forever.
    """  #306 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #306 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #306 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #306 (line in Coconut source)
        if not _coconut_match_check_2:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #312 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, ADNumber):  #312 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #312 (line in Coconut source)
                    if not _coconut_match_kwargs:  #312 (line in Coconut source)
                        _coconut_match_check_2 = True  #312 (line in Coconut source)
            if _coconut_match_check_2:  #312 (line in Coconut source)
                x = _coconut_match_set_name_x  #312 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(  #312 (line in Coconut source)
                    "reciprocal", (_coconut_left_section(_coconut.operator.truediv, 1)), (lambda _, r: -r * r,), (x,))  #313 (line in Coconut source)

        if not _coconut_match_check_2:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #315 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_2 = True  #315 (line in Coconut source)
            if _coconut_match_check_2:  #315 (line in Coconut source)
                x = _coconut_match_set_name_x  #315 (line in Coconut source)

                return 1 / x  #315 (line in Coconut source)



        if _coconut_match_check_2 is False:  #306 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reciprocal', _coconut_match_args, _coconut_match_kwargs)  #306 (line in Coconut source)




def _holds_anything(x: T.Any) -> bool:  #318 (line in Coconut source)
    """Whether x is one of Numeric.Backprop's variables, which can be vectors."""  #319 (line in Coconut source)
    return (_coconut.isinstance)(x, ADNumber) and x.holds_anything  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds_anything)  #318 (line in Coconut source)


def _is_number(x: T.Any) -> bool:  #323 (line in Coconut source)
    """Whether x can be a constant: anything that isn't a vector, or some other container of numbers."""  #324 (line in Coconut source)
    return (_coconut.isinstance)(x, ADNumber) or not (hasattr)(x, "__iter__")  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #323 (line in Coconut source)


if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def _power(x: T.Any, n: T.Any) -> T.Any:  #328 (line in Coconut source)

        _coconut_case_x_3 = x  #330 (line in Coconut source)
        _coconut_case_n_0 = n  #330 (line in Coconut source)
        if not (_is_number(_coconut_case_x_3) and _is_number(_coconut_case_n_0)):  #330 (line in Coconut source)
            return NotImplemented  #330 (line in Coconut source)
        _coconut_case_item_0 = n  #331 (line in Coconut source)
        if _coconut.bool():  #331 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, int)  #331 (line in Coconut source)
            _coconut_case_x_4 = x  #331 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_0  #331 (line in Coconut source)
            if _coconut_case_n_1 == 0:  #331 (line in Coconut source)
                return 1 if (_coconut.isinstance)(value(_coconut_case_x_4), int) else 1.0  #331 (line in Coconut source)
        _coconut_case_item_1 = x  #332 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Tower, _coconut.typing.cast(Tower, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #332 (line in Coconut source)
        _coconut_case_item_2 = n  #332 (line in Coconut source)
        if _coconut.bool():  #332 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2)  #332 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, int)  #332 (line in Coconut source)
            _coconut_case_x_5 = _coconut_case_item_1  #332 (line in Coconut source)
            _coconut_case_n_2 = _coconut_case_item_2  #332 (line in Coconut source)
            if _coconut_case_n_2 > 0:  #332 (line in Coconut source)
                return _repeated(_coconut_case_x_5, _coconut_case_n_2)  #332 (line in Coconut source)
        _coconut_case_item_3 = x  #333 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Tower, _coconut.typing.cast(Tower, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #333 (line in Coconut source)
        _coconut_case_item_4 = n  #333 (line in Coconut source)
        if _coconut.bool():  #333 (line in Coconut source)
            _coconut_case_x_6 = _coconut_case_n_3 = _coconut_sentinel  #333 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_3)  #333 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, int)  #333 (line in Coconut source)
            return 1 / _repeated(_coconut_case_x_6, -_coconut_case_n_3)  #333 (line in Coconut source)
        _coconut_case_item_5 = x  #334 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Tower, _coconut.typing.cast(Tower, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #334 (line in Coconut source)
        if _coconut.bool():  #334 (line in Coconut source)
            _coconut_case_x_7 = _coconut_case_n_4 = _coconut_sentinel  #334 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_4)  #334 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_n_4, ADNumber):  #334 (line in Coconut source)
                return _apply(f"power of {_coconut_case_n_4!r}", _coconut_complex_partial((_coconut.operator.pow), {1: _coconut_case_n_4}, 2, ()), (lambda x, y: _coconut_case_n_4 * y / x,), (_coconut_case_x_7,))  #335 (line in Coconut source)
        _coconut_case_x_8 = _coconut_case_n_5 = _coconut_sentinel  #336 (line in Coconut source)
        if not (_coconut.isinstance)(_coconut_case_n_5, ADNumber):  #336 (line in Coconut source)
            return _apply(f"power of {_coconut_case_n_5!r}", _coconut_complex_partial((_coconut.operator.pow), {1: _coconut_case_n_5}, 2, ()), (lambda x, _: _coconut_case_n_5 * x**(_coconut_case_n_5 - 1),), (_coconut_case_x_8,))  #337 (line in Coconut source)
        b = _coconut_case_x_9 = _coconut_sentinel  #338 (line in Coconut source)
        if not (_coconut.isinstance)(b, ADNumber):  #338 (line in Coconut source)
            return _apply(f"power from {b!r}", _coconut_partial((_coconut.operator.pow), b), (lambda _, y: _times_log(y, b),), (_coconut_case_x_9,))  #339 (line in Coconut source)
        _coconut_case_x_10 = _coconut_case_y_1 = _coconut_sentinel  #340 (line in Coconut source)
        return _apply(  #340 (line in Coconut source)
            "power", (_coconut.operator.pow), (lambda x, y, z: y * z / x, lambda x, _, z: _times_log(z, x)), (_coconut_case_x_10, _coconut_case_y_1))  #341 (line in Coconut source)


else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'T.Any', "n": 'T.Any', "return": 'T.Any'})  #328 (line in Coconut source)
    def _power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #328 (line in Coconut source)
        if not _coconut_match_check_3:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #330 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #330 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #330 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_10  #330 (line in Coconut source)
                if not _coconut_match_kwargs:  #330 (line in Coconut source)
                    _coconut_match_check_3 = True  #330 (line in Coconut source)
            if _coconut_match_check_3:  #330 (line in Coconut source)
                x = _coconut_match_set_name_x  #330 (line in Coconut source)
                n = _coconut_match_set_name_n  #330 (line in Coconut source)
                if not (_is_number(x) and _is_number(n)):  #330 (line in Coconut source)

                    return NotImplemented  #330 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_3 = False  #330 (line in Coconut source)

        if not _coconut_match_check_3:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #331 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #331 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #331 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, int):  #331 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12  #331 (line in Coconut source)
                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                        _coconut_match_check_3 = True  #331 (line in Coconut source)
            if _coconut_match_check_3:  #331 (line in Coconut source)
                x = _coconut_match_set_name_x  #331 (line in Coconut source)
                n = _coconut_match_set_name_n  #331 (line in Coconut source)
                if n == 0:  #331 (line in Coconut source)

                    return 1 if (_coconut.isinstance)(value(x), int) else 1.0  #331 (line in Coconut source)
                else:  #331 (line in Coconut source)
                    _coconut_match_check_3 = False  #331 (line in Coconut source)

        if not _coconut_match_check_3:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #332 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #332 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, Tower):  #332 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #332 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_14, int):  #332 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_14  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_3 = True  #332 (line in Coconut source)
            if _coconut_match_check_3:  #332 (line in Coconut source)
                x = _coconut_match_set_name_x  #332 (line in Coconut source)
                n = _coconut_match_set_name_n  #332 (line in Coconut source)
                if n > 0:  #332 (line in Coconut source)

                    return _coconut_tail_call_of(_repeated)(x, n)  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut_match_check_3 = False  #332 (line in Coconut source)

        if not _coconut_match_check_3:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #333 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #333 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, Tower):  #333 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #333 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_16, int):  #333 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_16  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_3 = True  #333 (line in Coconut source)
            if _coconut_match_check_3:  #333 (line in Coconut source)
                x = _coconut_match_set_name_x  #333 (line in Coconut source)
                n = _coconut_match_set_name_n  #333 (line in Coconut source)

                return 1 / _repeated(x, -n)  #333 (line in Coconut source)

        if not _coconut_match_check_3:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #334 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #334 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_17, Tower):  #334 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #334 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_18  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_3 = True  #334 (line in Coconut source)
            if _coconut_match_check_3:  #334 (line in Coconut source)
                x = _coconut_match_set_name_x  #334 (line in Coconut source)
                n = _coconut_match_set_name_n  #334 (line in Coconut source)
                if not (_coconut.isinstance)(n, ADNumber):  #334 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(f"power of {n!r}", _coconut_complex_partial((_coconut.operator.pow), {1: n}, 2, ()), (lambda x, y: n * y / x,), (x,))  #335 (line in Coconut source)
                else:  #334 (line in Coconut source)
                    _coconut_match_check_3 = False  #334 (line in Coconut source)

        if not _coconut_match_check_3:  #336 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #336 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #336 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #336 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19  #336 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_20  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_3 = True  #336 (line in Coconut source)
            if _coconut_match_check_3:  #336 (line in Coconut source)
                x = _coconut_match_set_name_x  #336 (line in Coconut source)
                n = _coconut_match_set_name_n  #336 (line in Coconut source)
                if not (_coconut.isinstance)(n, ADNumber):  #336 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(f"power of {n!r}", _coconut_complex_partial((_coconut.operator.pow), {1: n}, 2, ()), (lambda x, _: n * x**(n - 1),), (x,))  #337 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut_match_check_3 = False  #336 (line in Coconut source)

        if not _coconut_match_check_3:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #338 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #338 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_21  #338 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_3 = True  #338 (line in Coconut source)
            if _coconut_match_check_3:  #338 (line in Coconut source)
                b = _coconut_match_set_name_b  #338 (line in Coconut source)
                x = _coconut_match_set_name_x  #338 (line in Coconut source)
                if not (_coconut.isinstance)(b, ADNumber):  #338 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(f"power from {b!r}", _coconut_partial((_coconut.operator.pow), b), (lambda _, y: _times_log(y, b),), (x,))  #339 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    _coconut_match_check_3 = False  #338 (line in Coconut source)

        if not _coconut_match_check_3:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #340 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #340 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #340 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_24  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                    _coconut_match_check_3 = True  #340 (line in Coconut source)
            if _coconut_match_check_3:  #340 (line in Coconut source)
                x = _coconut_match_set_name_x  #340 (line in Coconut source)
                y = _coconut_match_set_name_y  #340 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(  #340 (line in Coconut source)
                    "power", (_coconut.operator.pow), (lambda x, y, z: y * z / x, lambda x, _, z: _times_log(z, x)), (x, y))  #341 (line in Coconut source)



        if _coconut_match_check_3 is False:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _power', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)




def _times_log(y: T.Any, x: T.Any) -> T.Any:  #345 (line in Coconut source)
    """y * log(x), which is 0 for a y of 0 even if x is 0, as in the derivative of 0 ** x."""  #346 (line in Coconut source)
    return y * log(x) if value(x) != 0 else 0 * y  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_log)  #345 (line in Coconut source)


if TYPE_CHECKING:  #350 (line in Coconut source)
    def _repeated(x: Tower, n: int) -> T.Any:  #350 (line in Coconut source)
        """x ** n, with only products, so that the derivatives of a polynomial of ints are ints."""  #350 (line in Coconut source)

        if n == 1:  #353 (line in Coconut source)
            return x  #353 (line in Coconut source)
        if n % 2 == 0:  #354 (line in Coconut source)
            _coconut_where_half_0 = _repeated(x, n // 2)  #355 (line in Coconut source)
            return _coconut_where_half_0 * _coconut_where_half_0  #354 (line in Coconut source)

        _coconut_where_half_1 = _repeated(x, n // 2)  #357 (line in Coconut source)


        return _coconut_where_half_1 * _coconut_where_half_1 * x  #356 (line in Coconut source)

else:  #350 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'Tower', "n": 'int', "return": 'T.Any'})  #350 (line in Coconut source)
    def _repeated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #350 (line in Coconut source)
        """x ** n, with only products, so that the derivatives of a polynomial of ints are ints."""  #350 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #350 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #350 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #350 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #350 (line in Coconut source)
        if not _coconut_match_check_4:  #353 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #353 (line in Coconut source)
                if _coconut_match_args[1] == 1:  #353 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #353 (line in Coconut source)
                    if not _coconut_match_kwargs:  #353 (line in Coconut source)
                        _coconut_match_check_4 = True  #353 (line in Coconut source)
            if _coconut_match_check_4:  #353 (line in Coconut source)
                x = _coconut_match_set_name_x  #353 (line in Coconut source)

                return x  #353 (line in Coconut source)

        if not _coconut_match_check_4:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #354 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #354 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #354 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_26  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_4 = True  #354 (line in Coconut source)
            if _coconut_match_check_4:  #354 (line in Coconut source)
                x = _coconut_match_set_name_x  #354 (line in Coconut source)
                n = _coconut_match_set_name_n  #354 (line in Coconut source)
                if n % 2 == 0:  #354 (line in Coconut source)

                    _coconut_where_half_0 = _repeated(x, n // 2)  #355 (line in Coconut source)
                    return _coconut_where_half_0 * _coconut_where_half_0  #354 (line in Coconut source)

                else:  #354 (line in Coconut source)
                    _coconut_match_check_4 = False  #354 (line in Coconut source)

        if not _coconut_match_check_4:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #356 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #356 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #356 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_28  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_4 = True  #356 (line in Coconut source)
            if _coconut_match_check_4:  #356 (line in Coconut source)
                x = _coconut_match_set_name_x  #356 (line in Coconut source)
                n = _coconut_match_set_name_n  #356 (line in Coconut source)

                _coconut_where_half_1 = _repeated(x, n // 2)  #357 (line in Coconut source)


                return _coconut_where_half_1 * _coconut_where_half_1 * x  #356 (line in Coconut source)


        if _coconut_match_check_4 is False:  #350 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _repeated', _coconut_match_args, _coconut_match_kwargs)  #350 (line in Coconut source)




_levels = _itertools.count(1)  #360 (line in Coconut source)


def new_level() -> int:  #363 (line in Coconut source)
    """The level of a new call, which is higher than those of the calls that it's in."""  #364 (line in Coconut source)
    return next(_levels)  # NOQA (each call needs a number of its own)  #365 (line in Coconut source)


# Forward mode:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new_level)  #363 (line in Coconut source)


class Forward(ADNumber):  #371 (line in Coconut source)
    """A number together with its derivative, the tangent."""  #372 (line in Coconut source)

    def __init__(self, primal: T.Any, tangent: T.Any, level: int) -> None:  #374 (line in Coconut source)
        super().__init__(primal, level)  #375 (line in Coconut source)
        self.tangent = tangent  # NOQA (setting the fields of a new object)  #376 (line in Coconut source)


    def _derived(self, y: T.Any, terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Forward:  #378 (line in Coconut source)
        return Forward(  #379 (line in Coconut source)
            y, reduce((_coconut.operator.add), [partial * x.tangent for x, partial in terms]), self.level)  #380 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #379 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #379 (line in Coconut source)

if TYPE_CHECKING:  #384 (line in Coconut source)
    def split(level: int, y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #384 (line in Coconut source)
        """
    The value and the derivative of the result of a function that was given
    Forwards of a level: something else is a constant.
    """  #384 (line in Coconut source)

        _coconut_case_item_6 = y  #390 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Forward, _coconut.typing.cast(Forward, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #390 (line in Coconut source)
        if _coconut.bool():  #390 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_5)  #390 (line in Coconut source)
            _coconut_case_y_2 = _coconut_case_item_6  #390 (line in Coconut source)
            if _coconut_case_y_2.level == level:  #390 (line in Coconut source)
                return (_coconut_case_y_2.primal, _coconut_case_y_2.tangent)  #390 (line in Coconut source)
        return (y, 0 * y)  #391 (line in Coconut source)


# Reverse mode:


else:  #384 (line in Coconut source)
    @_coconut_match_params('0 level, y', {"level": 'int', "y": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #384 (line in Coconut source)
    def split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #384 (line in Coconut source)
        """
    The value and the derivative of the result of a function that was given
    Forwards of a level: something else is a constant.
    """  #384 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #384 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #384 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #384 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #384 (line in Coconut source)
        if not _coconut_match_check_5:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #390 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #390 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_29  #390 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_30, Forward):  #390 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_30  #390 (line in Coconut source)
                    if not _coconut_match_kwargs:  #390 (line in Coconut source)
                        _coconut_match_check_5 = True  #390 (line in Coconut source)
            if _coconut_match_check_5:  #390 (line in Coconut source)
                level = _coconut_match_set_name_level  #390 (line in Coconut source)
                y = _coconut_match_set_name_y  #390 (line in Coconut source)
                if y.level == level:  #390 (line in Coconut source)

                    return (y.primal, y.tangent)  #390 (line in Coconut source)
                else:  #390 (line in Coconut source)
                    _coconut_match_check_5 = False  #390 (line in Coconut source)

        if not _coconut_match_check_5:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #391 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_31  #391 (line in Coconut source)
                if not _coconut_match_kwargs:  #391 (line in Coconut source)
                    _coconut_match_check_5 = True  #391 (line in Coconut source)
            if _coconut_match_check_5:  #391 (line in Coconut source)
                y = _coconut_match_set_name_y  #391 (line in Coconut source)

                return (y, 0 * y)  #391 (line in Coconut source)






        if _coconut_match_check_5 is False:  #384 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def split', _coconut_match_args, _coconut_match_kwargs)  #384 (line in Coconut source)




class Reverse(ADNumber):  #397 (line in Coconut source)
    """
    A place on a tape: the list of what each number was computed from, as
    (place, derivative by it) pairs.
    """  #401 (line in Coconut source)

    def __init__(  #403 (line in Coconut source)
        self,  #404 (line in Coconut source)
        primal: T.Any,  #405 (line in Coconut source)
        tape: T.List[T.List[(_coconut.typing.Tuple[int, T.Any])]],  #406 (line in Coconut source)
        place: int,  #407 (line in Coconut source)
        level: int  #408 (line in Coconut source)
        ) -> None:  #409 (line in Coconut source)
        super().__init__(primal, level)  #410 (line in Coconut source)
        self.tape = tape  # NOQA (setting the fields of a new object)  #411 (line in Coconut source)
        self.place = place  # NOQA (setting the fields of a new object)  #412 (line in Coconut source)


    def _derived(self, y: T.Any, terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Reverse:  #414 (line in Coconut source)
        place = len(self.tape)  #415 (line in Coconut source)
        self.tape.append([(x.place, partial) for x, partial in terms])  # NOQA (the tape is what records the computation)  #416 (line in Coconut source)
        return Reverse(y, self.tape, place, self.level)  #417 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #417 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #417 (line in Coconut source)

def variables(xs: T.List[T.Any]) -> (_coconut.typing.Tuple[int, T.List[Reverse]]):  #420 (line in Coconut source)
    """The level of a new tape, and a variable on it for each number."""  #421 (line in Coconut source)
    _coconut_where_level_0 = new_level()  #423 (line in Coconut source)
    _coconut_where_tape_0: T.List[T.List[(_coconut.typing.Tuple[int, T.Any])]] = [[] for _ in xs]  #424 (line in Coconut source)


    return (_coconut_where_level_0, [Reverse(x, _coconut_where_tape_0, i, _coconut_where_level_0) for i, x in enumerate(xs)])  #422 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(variables)  #420 (line in Coconut source)


if TYPE_CHECKING:  #427 (line in Coconut source)
    def sensitivities(level: int, xs: T.List[T.Any], y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #427 (line in Coconut source)
        """
    The value of the result of a function that was given the variables of a tape,
    and its derivative by each of them.
    """  #427 (line in Coconut source)

        _coconut_case_item_7 = y  #433 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Reverse, _coconut.typing.cast(Reverse, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #433 (line in Coconut source)
        if _coconut.bool():  #433 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_6)  #433 (line in Coconut source)
            _coconut_case_y_3 = _coconut_case_item_7  #433 (line in Coconut source)
            if _coconut_case_y_3.level == level:  #433 (line in Coconut source)
                totals: T.List[T.Any] = [None,] * _coconut_case_y_3.place + [1,]  #434 (line in Coconut source)

                def contribute(i: int) -> None:  #436 (line in Coconut source)
                    if totals[i] is not None:  #437 (line in Coconut source)
                        consume(  #438 (line in Coconut source)
                            (_add_to(totals, j, totals[i] * partial) for j, partial in _coconut_case_y_3.tape[i]))  #439 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(contribute, None, lambda: {"int": lambda: int})  #436 (line in Coconut source)


                consume(map(contribute, range(_coconut_case_y_3.place, len(xs) - 1, -1)))  #442 (line in Coconut source)
                return (  #443 (line in Coconut source)
                    _coconut_case_y_3.primal, [  #444 (line in Coconut source)
                        _zero_or(totals[i] if i < len(totals) else None) * _one(x)  #446 (line in Coconut source)
                        for i, x in enumerate(xs)])  #447 (line in Coconut source)
        return (y, [0 * x for x in xs])  #450 (line in Coconut source)


else:  #427 (line in Coconut source)
    @_coconut_match_params('0 level, xs, y', {"level": 'int', "xs": 'T.List[T.Any]', "y": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.List[T.Any]])'})  #427 (line in Coconut source)
    def sensitivities(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #427 (line in Coconut source)
        """
    The value of the result of a function that was given the variables of a tape,
    and its derivative by each of them.
    """  #427 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #427 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #427 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #427 (line in Coconut source)
        if not _coconut_match_check_6:  #433 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #433 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #433 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #433 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #433 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_32  #433 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_33  #433 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_34, Reverse):  #433 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_34  #433 (line in Coconut source)
                    if not _coconut_match_kwargs:  #433 (line in Coconut source)
                        _coconut_match_check_6 = True  #433 (line in Coconut source)
            if _coconut_match_check_6:  #433 (line in Coconut source)
                level = _coconut_match_set_name_level  #433 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #433 (line in Coconut source)
                y = _coconut_match_set_name_y  #433 (line in Coconut source)
                if y.level == level:  #433 (line in Coconut source)

                    totals: T.List[T.Any] = [None,] * y.place + [1,]  #434 (line in Coconut source)

                    def contribute(i: int) -> None:  #436 (line in Coconut source)
                        if totals[i] is not None:  #437 (line in Coconut source)
                            consume(  #438 (line in Coconut source)
                                (_add_to(totals, j, totals[i] * partial) for j, partial in y.tape[i]))  #439 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(contribute, None, lambda: {"int": lambda: int})  #436 (line in Coconut source)


                    consume(map(contribute, range(y.place, len(xs) - 1, -1)))  #442 (line in Coconut source)
                    return (y.primal, [  #444 (line in Coconut source)
                            _zero_or(totals[i] if i < len(totals) else None) * _one(x)  #446 (line in Coconut source)
                            for i, x in enumerate(xs)])  #447 (line in Coconut source)
                else:  #433 (line in Coconut source)
                    _coconut_match_check_6 = False  #433 (line in Coconut source)

        if not _coconut_match_check_6:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #450 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #450 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #450 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_35  #450 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_36  #450 (line in Coconut source)
                if not _coconut_match_kwargs:  #450 (line in Coconut source)
                    _coconut_match_check_6 = True  #450 (line in Coconut source)
            if _coconut_match_check_6:  #450 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #450 (line in Coconut source)
                y = _coconut_match_set_name_y  #450 (line in Coconut source)

                return (y, [0 * x for x in xs])  #450 (line in Coconut source)



        if _coconut_match_check_6 is False:  #427 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sensitivities', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)




def _add_to(totals: T.List[T.Any], i: int, x: T.Any) -> None:  #453 (line in Coconut source)
    totals[i] = x if totals[i] is None else totals[i] + x  # NOQA (going backwards through a tape is for doing this quickly)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_to)  #453 (line in Coconut source)


def _zero_or(total: T.Any) -> T.Any:  #457 (line in Coconut source)
    return (0 if total is None else total)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zero_or)  #457 (line in Coconut source)


def _one(x: T.Any) -> T.Any:  #460 (line in Coconut source)
    """1, as the type of number that x is, so that derivatives by a float are floats."""  #461 (line in Coconut source)
    return 1.0 if (_coconut.isinstance)(value(x), float) else 1  #462 (line in Coconut source)


# Towers of derivatives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #460 (line in Coconut source)


class _Entry():  #468 (line in Coconut source)
    """
    The derivatives of one number on a tape of towers: those that are known,
    and the (derivative by, number) pairs that the next ones come from.
    """  #472 (line in Coconut source)

    def __init__(self, known: T.List[T.Any]) -> None:  #474 (line in Coconut source)
        self.known = known  # NOQA (setting the fields of a new object)  #475 (line in Coconut source)
        self.terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = []  # NOQA (setting the fields of a new object)  #476 (line in Coconut source)
        self.degree: float = _math.inf  # NOQA (setting the fields of a new object)  #477 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (setting the fields of a new object)  #477 (line in Coconut source)

class _TowerTape():  #480 (line in Coconut source)
    """The numbers of a computation, in order, and the ones that are functions of one other, by which they are."""  #481 (line in Coconut source)

    def __init__(self) -> None:  #483 (line in Coconut source)
        self.entries: T.List[_Entry] = []  # NOQA (setting the fields of a new object)  #484 (line in Coconut source)
        self.functions: T.Dict[(_coconut.typing.Tuple[str, int]), Tower] = {}  # NOQA (setting the fields of a new object)  #485 (line in Coconut source)
        self.order = 0  # NOQA (setting the fields of a new object)  #486 (line in Coconut source)


    def add(self, entry: _Entry) -> int:  #488 (line in Coconut source)
        self.entries.append(entry)  # NOQA (the tape is what records the computation)  #489 (line in Coconut source)
        return len(self.entries) - 1  #490 (line in Coconut source)


    def extend(self, order: int) -> None:  #492 (line in Coconut source)
        """
        Finds derivatives up to an order, one order at a time for everything
        on the tape, since one of an order only needs the lower orders of what
        comes after it on the tape.
        """  #497 (line in Coconut source)
        consume(map(self._extend_to, range(self.order + 1, order + 1)))  #498 (line in Coconut source)


    def _extend_to(self, order: int) -> None:  #500 (line in Coconut source)
        consume(map(_coconut_partial(self._next_of, order), self.entries))  #501 (line in Coconut source)
        self.order = order  # NOQA (remembering what's been worked out)  #502 (line in Coconut source)


    def _next_of(self, order: int, entry: _Entry) -> None:  #504 (line in Coconut source)
        if entry.terms:  #505 (line in Coconut source)
            entry.known.append(self._next(order, entry.terms))  # NOQA (remembering what's been worked out)  #506 (line in Coconut source)
        elif order >= len(entry.known):  #507 (line in Coconut source)
            entry.known.append(0)  # NOQA (remembering what's been worked out)  #508 (line in Coconut source)


    def _next(self, n: int, terms: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #510 (line in Coconut source)
        """The nth derivative of y, where y' is the sum of p * x' for each (p, x): by Leibniz's rule."""  #511 (line in Coconut source)
        return reduce((_coconut.operator.add), [  #512 (line in Coconut source)
            _math.comb(n - 1, k) * self._at(p, k) * self._at(x, n - k)  #513 (line in Coconut source)
            for p, x in terms for k in range(n) if k == 0 or self.degree(p) >= k])  #514 (line in Coconut source)


    def degree(self, x: T.Any) -> float:  #517 (line in Coconut source)
        """The highest order of derivative of a number that isn't known to be 0."""  #518 (line in Coconut source)
        return x.entry.degree if (_coconut.isinstance)(x, Tower) and x.tape is self else 0  #519 (line in Coconut source)


    def _at(self, x: T.Any, order: int) -> T.Any:  #521 (line in Coconut source)
        """A derivative of a number that's on the tape, or of a constant."""  #522 (line in Coconut source)
        return (self.entries[x.place].known[order]  #524 (line in Coconut source)
            if (_coconut.isinstance)(x, Tower) and x.tape is self  #525 (line in Coconut source)
            else x  #526 (line in Coconut source)
            if order == 0  #527 (line in Coconut source)
            else 0)  #528 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #523 (line in Coconut source)

class Tower(ADNumber):  #532 (line in Coconut source)
    """A number together with all of its derivatives, which are kept on a tape."""  #533 (line in Coconut source)

    def __init__(self, primal: T.Any, tape: _TowerTape, place: int, level: int) -> None:  #535 (line in Coconut source)
        super().__init__(primal, level)  #536 (line in Coconut source)
        self.tape = tape  # NOQA (setting the fields of a new object)  #537 (line in Coconut source)
        self.place = place  # NOQA (setting the fields of a new object)  #538 (line in Coconut source)


    @property  #540 (line in Coconut source)
    def entry(self) -> _Entry:  #541 (line in Coconut source)
        return self.tape.entries[self.place]  #541 (line in Coconut source)


    def _lifted(  #543 (line in Coconut source)
        self,  #544 (line in Coconut source)
        name: str,  #545 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any],  #546 (line in Coconut source)
        partials: Partials,  #547 (line in Coconut source)
        args: T.Tuple[T.Any, ...]  #548 (line in Coconut source)
        ) -> T.Any:  #549 (line in Coconut source)
        key = (name, self.place)  #550 (line in Coconut source)
        if len(args) == 1 and key in self.tape.functions:  #551 (line in Coconut source)
            return self.tape.functions[key]  #552 (line in Coconut source)
        y = func(*[_value(self.level, x) for x in args])  #553 (line in Coconut source)
        entry = _Entry([y,])  #554 (line in Coconut source)
        tower = Tower(y, self.tape, self.tape.add(entry), self.level)  #555 (line in Coconut source)
        if len(args) == 1:  #556 (line in Coconut source)
            # the derivative of sin(x) is cos(x), whose own is -sin(x), which has to be this one
            self.tape.functions[key] = tower  # NOQA (remembering what's been worked out)  #558 (line in Coconut source)
        by_each = _by_quotient_of_towers if name == "div" else partials  #559 (line in Coconut source)
        entry.terms = [(partial(*args, tower), x) for x, partial in zip(args, by_each) if _is_active(self.level, x)]  # NOQA (a derivative can be in terms of the number itself)  #560 (line in Coconut source)
        entry.degree = max((self.tape.degree(p) + self.tape.degree(x) for p, x in entry.terms))  # NOQA (as above)  #563 (line in Coconut source)
        return tower  #564 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #564 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #564 (line in Coconut source)

def towers(xss: T.List[T.List[T.Any]]) -> (_coconut.typing.Tuple[int, T.List[T.Any]]):  #567 (line in Coconut source)
    """The level of a new tape, and a variable on it for each number's derivatives (itself, then its first, ...)."""  #568 (line in Coconut source)
    level = new_level()  #569 (line in Coconut source)
    tape = _TowerTape()  #570 (line in Coconut source)

    def variable(xs: T.List[T.Any]) -> Tower:  #572 (line in Coconut source)
        entry = _Entry(list(xs))  #573 (line in Coconut source)
        entry.degree = len(xs) - 1  # NOQA (setting the fields of a new object)  #574 (line in Coconut source)
        return Tower(xs[0], tape, tape.add(entry), level)  #575 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(variable, None, lambda: {"T": lambda: T, "Tower": lambda: Tower})  #572 (line in Coconut source)


    return (level, list(map(variable, xss)))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(towers)  #567 (line in Coconut source)


if TYPE_CHECKING:  #580 (line in Coconut source)
    def derivatives(level: int, y: T.Any) -> _coconut.typing.Iterable[T.Any]:  #580 (line in Coconut source)
        """All of the derivatives of a Tower, starting with its value (or just that for a constant); there may be no end to them."""  #580 (line in Coconut source)

        _coconut_case_item_8 = y  #583 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Tower, _coconut.typing.cast(Tower, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #583 (line in Coconut source)
        if _coconut.bool():  #583 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_8, _coconut_case_instance_7)  #583 (line in Coconut source)
            _coconut_case_y_4 = _coconut_case_item_8  #583 (line in Coconut source)
            if _coconut_case_y_4.level == level:  #583 (line in Coconut source)
                def derivative(n: int) -> T.Any:  #584 (line in Coconut source)
                    _coconut_case_y_4.tape.extend(n)  # NOQA (the tape)  #585 (line in Coconut source)
                    return _coconut_case_y_4.entry.known[n]  #586 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivative, None, lambda: {"int": lambda: int, "T": lambda: T})  #584 (line in Coconut source)


                return map(  #588 (line in Coconut source)
                    derivative,  #589 (line in Coconut source)
                    count() if _coconut_case_y_4.entry.degree == _math.inf else range(int(_coconut_case_y_4.entry.degree) + 1))  #590 (line in Coconut source)
        return [y,]  #592 (line in Coconut source)


else:  #580 (line in Coconut source)
    @_coconut_match_params('0 level, y', {"level": 'int', "y": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #580 (line in Coconut source)
    def derivatives(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #580 (line in Coconut source)
        """All of the derivatives of a Tower, starting with its value (or just that for a constant); there may be no end to them."""  #580 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #580 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #580 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #580 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #580 (line in Coconut source)
        if not _coconut_match_check_7:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #583 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #583 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #583 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_37  #583 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_38, Tower):  #583 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_38  #583 (line in Coconut source)
                    if not _coconut_match_kwargs:  #583 (line in Coconut source)
                        _coconut_match_check_7 = True  #583 (line in Coconut source)
            if _coconut_match_check_7:  #583 (line in Coconut source)
                level = _coconut_match_set_name_level  #583 (line in Coconut source)
                y = _coconut_match_set_name_y  #583 (line in Coconut source)
                if y.level == level:  #583 (line in Coconut source)

                    def derivative(n: int) -> T.Any:  #584 (line in Coconut source)
                        y.tape.extend(n)  # NOQA (the tape)  #585 (line in Coconut source)
                        return y.entry.known[n]  #586 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivative, None, lambda: {"int": lambda: int, "T": lambda: T})  #584 (line in Coconut source)


                    return map(  #588 (line in Coconut source)
                        derivative,  #589 (line in Coconut source)
                        count() if y.entry.degree == _math.inf else range(int(y.entry.degree) + 1))  #590 (line in Coconut source)
                else:  #583 (line in Coconut source)
                    _coconut_match_check_7 = False  #583 (line in Coconut source)

        if not _coconut_match_check_7:  #592 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #592 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #592 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #592 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_39  #592 (line in Coconut source)
                if not _coconut_match_kwargs:  #592 (line in Coconut source)
                    _coconut_match_check_7 = True  #592 (line in Coconut source)
            if _coconut_match_check_7:  #592 (line in Coconut source)
                y = _coconut_match_set_name_y  #592 (line in Coconut source)

                return [y,]  #592 (line in Coconut source)



        if _coconut_match_check_7 is False:  #580 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def derivatives', _coconut_match_args, _coconut_match_kwargs)  #580 (line in Coconut source)




__all__ = [  #595 (line in Coconut source)
    "ADNumber",  #596 (line in Coconut source)
    "Forward",  #597 (line in Coconut source)
    "Reverse",  #598 (line in Coconut source)
    "Tower",  #599 (line in Coconut source)
    "value",  #600 (line in Coconut source)
    "new_level",  #601 (line in Coconut source)
    "split",  #602 (line in Coconut source)
    "variables",  #603 (line in Coconut source)
    "sensitivities",  #604 (line in Coconut source)
    "towers",  #605 (line in Coconut source)
    "derivatives"]  #606 (line in Coconut source)
