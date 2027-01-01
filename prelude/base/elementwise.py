#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x607e7f49

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/base/elementwise.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numbers that hold other numbers, whose arithmetic is done to each of them: what the
vectors of prelude.Linear and prelude.Numeric.LinearAlgebra have in common.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.num import FloatingNumber  #8 (line in Coconut source)
from prelude.base.num import acos  #8 (line in Coconut source)
from prelude.base.num import acosh  #8 (line in Coconut source)
from prelude.base.num import asin  #8 (line in Coconut source)
from prelude.base.num import asinh  #8 (line in Coconut source)
from prelude.base.num import atan  #8 (line in Coconut source)
from prelude.base.num import atanh  #8 (line in Coconut source)
from prelude.base.num import cos  #8 (line in Coconut source)
from prelude.base.num import cosh  #8 (line in Coconut source)
from prelude.base.num import exp  #8 (line in Coconut source)
from prelude.base.num import expm1  #8 (line in Coconut source)
from prelude.base.num import log  #8 (line in Coconut source)
from prelude.base.num import log1p  #8 (line in Coconut source)
from prelude.base.num import signum  #8 (line in Coconut source)
from prelude.base.num import sin  #8 (line in Coconut source)
from prelude.base.num import sinh  #8 (line in Coconut source)
from prelude.base.num import sqrt  #8 (line in Coconut source)
from prelude.base.num import tan  #8 (line in Coconut source)
from prelude.base.num import tanh  #8 (line in Coconut source)
from prelude.base.types import error  #29 (line in Coconut source)


class Elementwise(FloatingNumber):  #32 (line in Coconut source)
    """
    The base class of types whose elements are numbers, that are numbers themselves.

    A type defines _arithmetic, for functions of two numbers, and _over, for functions of one.
    """  #37 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)

    @_coconut_tco  #40 (line in Coconut source)
    def _arithmetic(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #40 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #40 (line in Coconut source)
            "_arithmetic isn't defined")  #41 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def _over(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #44 (line in Coconut source)
        return _coconut_tail_call_of(error)("_over isn't defined")  #44 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #46 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #46 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.add), other)  # type: ignore[override]  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Self:  #48 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.add), other)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Self:  #50 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut_minus), other)  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Self:  #52 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)(  #52 (line in Coconut source)
            (lambda x, y: y - x), other)  #53 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #56 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #56 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.mul), other)  # type: ignore[override]  #56 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #58 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #58 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((lambda x, y: y * x), other)  # type: ignore[override]  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Self:  #60 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.truediv), other)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Self:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)(  #62 (line in Coconut source)
            (lambda x, y: y / x), other)  #63 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Self:  #66 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.pow), other)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Self:  #68 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)(  #68 (line in Coconut source)
            (lambda x, y: y**x), other)  #69 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __neg__(self) -> T.Self:  #72 (line in Coconut source)
        return _coconut_tail_call_of(self._over)((_coconut_minus))  #72 (line in Coconut source)


    def __pos__(self) -> T.Self:  #74 (line in Coconut source)
        return self  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __abs__(self) -> T.Self:  #76 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(abs)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __signum__(self) -> T.Self:  #78 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(signum)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __exp__(self) -> T.Self:  #80 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(exp)  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __expm1__(self) -> T.Self:  #82 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(expm1)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __log__(self) -> T.Self:  #84 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(log)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __log1p__(self) -> T.Self:  #86 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(log1p)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __sqrt__(self) -> T.Self:  #88 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(sqrt)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __sin__(self) -> T.Self:  #90 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(sin)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __cos__(self) -> T.Self:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(cos)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __tan__(self) -> T.Self:  #94 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(tan)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __asin__(self) -> T.Self:  #96 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(asin)  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __acos__(self) -> T.Self:  #98 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(acos)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __atan__(self) -> T.Self:  #100 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(atan)  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __sinh__(self) -> T.Self:  #102 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(sinh)  #102 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __cosh__(self) -> T.Self:  #104 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(cosh)  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __tanh__(self) -> T.Self:  #106 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(tanh)  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __asinh__(self) -> T.Self:  #108 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(asinh)  #108 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __acosh__(self) -> T.Self:  #110 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(acosh)  #110 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def __atanh__(self) -> T.Self:  #112 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(atanh)  #112 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #112 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #112 (line in Coconut source)

__all__ = ["Elementwise",]  #115 (line in Coconut source)
