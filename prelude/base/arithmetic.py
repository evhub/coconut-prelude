#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e323b77

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../prelude-source/base/arithmetic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Base class for Applicatives that do arithmetic on their results, which in
Haskell have an instance (Num a) => Num (f a).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)


class LiftedNum():  #11 (line in Coconut source)
    """
    x + y is liftA2((+), x, y), and the same goes for the other operators; if
    y isn't in the Applicative, it's a constant, as a literal is in Haskell.
    """  #15 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)

    def __init_subclass__(cls, **kwargs: T.Any) -> None:  #18 (line in Coconut source)
        super().__init_subclass__(**kwargs)  #19 (line in Coconut source)
# a data type defines the operators that tuple has itself, to turn them off, which hides a base class's
        (consume)((map)(lambda name: setattr(cls, name, LiftedNum.__dict__[name]), ("__add__", "__radd__", "__mul__", "__rmul__")))  # NOQA (each data type gets its own copies)  #21 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def _with(self, op: T.Any, other: T.Any, flipped: bool=False) -> T.Any:  #25 (line in Coconut source)
        if (isinstance)(other, LiftedNum):  #26 (line in Coconut source)
            return _coconut_tail_call_of(liftA2)(op, self, other)  #26 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: op(other, x) if flipped else op(x, other), self)  #27 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #30 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other)  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #32 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other, True)  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #34 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #36 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other, True)  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #38 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mul), other)  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #40 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mul), other, True)  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #42 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.truediv), other)  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #44 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.truediv), other, True)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __floordiv__(self, other: T.Any) -> T.Any:  #46 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.floordiv), other)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __rfloordiv__(self, other: T.Any) -> T.Any:  #48 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.floordiv), other, True)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __mod__(self, other: T.Any) -> T.Any:  #50 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mod), other)  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __rmod__(self, other: T.Any) -> T.Any:  #52 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mod), other, True)  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.pow), other)  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Any:  #56 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.pow), other, True)  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __neg__(self) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: -x, self)  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __abs__(self) -> T.Any:  #60 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(abs, self)  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)

__all__ = ["LiftedNum",]  #63 (line in Coconut source)
