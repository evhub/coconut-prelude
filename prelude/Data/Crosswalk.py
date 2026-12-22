#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46f3d934

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/Data/Crosswalk.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Crosswalk: traverse for Align instead of Applicative (the semialign
package). Where traverse zips its results together, crosswalk aligns them,
so nothing is cut off when one result is shorter than another:

    crosswalk(n => range(n), [1, 3, 2]) == [[0, 0, 0], [1, 1], [2]]
    sequenceL([[1, 2], [3]]) == [[1, 3], [2]]

Instances: lists (and other iterables), Maybe, These, Identity, and any type
with a __crosswalk__(self, func) method.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import rebuild  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.foldable import foldr  #19 (line in Coconut source)
from prelude.Data.These import This  #20 (line in Coconut source)
from prelude.Data.These import That  #20 (line in Coconut source)
from prelude.Data.These import These  #20 (line in Coconut source)
from prelude.Data.These import these  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #21 (line in Coconut source)
from prelude.Data.Align import nil  #22 (line in Coconut source)
from prelude.Data.Align import alignWith  #22 (line in Coconut source)


#: these(x => [x], ident, (x, rest) => [x] + rest): prepends a here to a there
_cons: _coconut.typing.Callable[[T.Any], T.List[T.Any]] = _coconut_lambda_partial(these, lambda x: [x,], ident, lambda x, rest: [x, *rest])  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def crosswalk(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #29 (line in Coconut source)
        """
    crosswalk :: (Crosswalk t, Align f) => (a -> f b) -> t a -> f (t b)
    """  #29 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_mark_as_match  #32 (line in Coconut source)
    def crosswalk(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """
    crosswalk :: (Crosswalk t, Align f) => (a -> f b) -> t a -> f (t b)
    """  #29 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #29 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #29 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #29 (line in Coconut source)
        if TYPE_CHECKING:  #29 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #29 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #34 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #34 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                func = _coconut_sentinel  #34 (line in Coconut source)
                xs = _coconut_sentinel  #34 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #34 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #34 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #34 (line in Coconut source)
                    func = _coconut_match_set_name_func  #34 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #34 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #34 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(xs, "__crosswalk__")):  #34 (line in Coconut source)
                _coconut_match_check_0 = False  #34 (line in Coconut source)

            if _coconut_match_check_0:  #34 (line in Coconut source)

                    if TYPE_CHECKING:  #34 (line in Coconut source)
                        assert (defines)(xs, "__crosswalk__")  #34 (line in Coconut source)
                    return _coconut_tail_call_of(method(xs, "__crosswalk__"))(func)  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Nothing)):  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_sentinel  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_sentinel  #35 (line in Coconut source)
                    _coconut_match_temp_4 = False  # type: _coconut.bool  #35 (line in Coconut source)
                if _coconut_match_args_len == 2:  #35 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #35 (line in Coconut source)
                    _coconut_match_temp_5 = Nothing  #35 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, _coconut_match_temp_5)):  #35 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(_coconut_match_temp_5, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_5)  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    _coconut_match_check_0 = False  #35 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #35 (line in Coconut source)
                        if _coconut_match_temp_3:  #35 (line in Coconut source)
                            _coconut_match_temp_6 = (_coconut_tuple_len(_coconut_match_temp_2) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_2, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_match_temp_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_2, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_2, i) == _coconut.getattr(_coconut_match_temp_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_2, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_2, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_2) == 0  #35 (line in Coconut source)
                            if _coconut_match_temp_6:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)

                    if not _coconut_match_check_0:  #35 (line in Coconut source)
                        if not _coconut_match_temp_3:  #35 (line in Coconut source)
                            if TYPE_CHECKING:  #35 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_2, Nothing)  #35 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_self_match(Nothing, _coconut_match_temp_2)  #35 (line in Coconut source)
                            else:  #35 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_self_match(Nothing, _coconut_match_temp_2)  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                        if _coconut_match_check_0:  #35 (line in Coconut source)
                            _coconut_match_check_0 = False  #35 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #35 (line in Coconut source)
                                if _coconut_match_temp_4:  #35 (line in Coconut source)
                                    _coconut_match_check_0 = True  #35 (line in Coconut source)

                            if not _coconut_match_check_0:  #35 (line in Coconut source)
                                if not _coconut_match_temp_4:  #35 (line in Coconut source)
                                    _coconut_match_check_0 = True  #35 (line in Coconut source)





            if _coconut_match_check_0:  #35 (line in Coconut source)

                    return nil  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], Just)):  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #36 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_sentinel  #36 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_sentinel  #36 (line in Coconut source)
                    _coconut_match_temp_9 = False  # type: _coconut.bool  #36 (line in Coconut source)
                    func = _coconut_sentinel  #36 (line in Coconut source)
                    x = _coconut_sentinel  #36 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #36 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #36 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #36 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_10  #36 (line in Coconut source)
                    _coconut_match_temp_11 = Just  #36 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, _coconut_match_temp_11)):  #36 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    _coconut_match_check_0 = False  #36 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #36 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #36 (line in Coconut source)
                        if _coconut_match_temp_8:  #36 (line in Coconut source)
                            if TYPE_CHECKING:  #36 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_7  #36 (line in Coconut source)
                            else:  #36 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_tuple_getitem(_coconut_match_temp_7, _coconut_all_fields)  #36 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) >= 1:  #36 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_12[0]  #36 (line in Coconut source)
                                _coconut_match_temp_13 = (_coconut.len(_coconut_match_temp_12) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_12) <= _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_7, "_coconut_data_defaults", {}) and _coconut_match_temp_12[i] == _coconut.getattr(_coconut_match_temp_7, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_7, "__match_args__") else _coconut.len(_coconut_match_temp_12) == 1  #36 (line in Coconut source)
                                if _coconut_match_temp_13:  #36 (line in Coconut source)
                                    _coconut_match_check_0 = True  #36 (line in Coconut source)
                        if _coconut_match_check_0:  #36 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #36 (line in Coconut source)
                                x = _coconut_match_set_name_x  #36 (line in Coconut source)

                    if not _coconut_match_check_0:  #36 (line in Coconut source)
                        if not _coconut_match_temp_8:  #36 (line in Coconut source)
                            if TYPE_CHECKING:  #36 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_7, Just)  #36 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_self_match(Just, _coconut_match_temp_7)  #36 (line in Coconut source)
                            else:  #36 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_self_match(Just, _coconut_match_temp_7)  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                        if _coconut_match_check_0:  #36 (line in Coconut source)
                            _coconut_match_check_0 = False  #36 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #36 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #36 (line in Coconut source)
                                if _coconut_match_temp_9:  #36 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_7  #36 (line in Coconut source)
                                    _coconut_match_check_0 = True  #36 (line in Coconut source)
                                if _coconut_match_check_0:  #36 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #36 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #36 (line in Coconut source)

                            if not _coconut_match_check_0:  #36 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #36 (line in Coconut source)
                                if not _coconut_match_temp_9:  #36 (line in Coconut source)
                                    _coconut_match_temp_14 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #36 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_14) is not _coconut.tuple:  #36 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #36 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_14) < 1:  #36 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_14),))  #36 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_7, _coconut_match_temp_14[0], _coconut_sentinel)  #36 (line in Coconut source)
                                    if _coconut_match_temp_15 is not _coconut_sentinel:  #36 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_15  #36 (line in Coconut source)
                                        _coconut_match_check_0 = True  #36 (line in Coconut source)
                                if _coconut_match_check_0:  #36 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #36 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #36 (line in Coconut source)




                if _coconut_match_check_0:  #36 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #36 (line in Coconut source)
                        func = _coconut_match_set_name_func  #36 (line in Coconut source)

            if _coconut_match_check_0:  #36 (line in Coconut source)

                    return fmap(Just, func(x))  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], This)):  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if TYPE_CHECKING:  #37 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_sentinel  #37 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_sentinel  #37 (line in Coconut source)
                    _coconut_match_temp_18 = False  # type: _coconut.bool  #37 (line in Coconut source)
                if _coconut_match_args_len == 2:  #37 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #37 (line in Coconut source)
                    _coconut_match_temp_19 = This  #37 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, _coconut_match_temp_19)):  #37 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut.getattr(_coconut_match_temp_19, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_19)  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #37 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #37 (line in Coconut source)
                        if _coconut_match_temp_17:  #37 (line in Coconut source)
                            if TYPE_CHECKING:  #37 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_16  #37 (line in Coconut source)
                            else:  #37 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_tuple_getitem(_coconut_match_temp_16, _coconut_all_fields)  #37 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_20) >= 1:  #37 (line in Coconut source)
                                _coconut_match_temp_21 = (_coconut.len(_coconut_match_temp_20) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_20) <= _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {}) and _coconut_match_temp_20[i] == _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_16, "__match_args__") else _coconut.len(_coconut_match_temp_20) == 1  #37 (line in Coconut source)
                                if _coconut_match_temp_21:  #37 (line in Coconut source)
                                    _coconut_match_check_0 = True  #37 (line in Coconut source)

                    if not _coconut_match_check_0:  #37 (line in Coconut source)
                        if not _coconut_match_temp_17:  #37 (line in Coconut source)
                            if TYPE_CHECKING:  #37 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_16, This)  #37 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_self_match(This, _coconut_match_temp_16)  #37 (line in Coconut source)
                            else:  #37 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_self_match(This, _coconut_match_temp_16)  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                        if _coconut_match_check_0:  #37 (line in Coconut source)
                            _coconut_match_check_0 = False  #37 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #37 (line in Coconut source)
                                if _coconut_match_temp_18:  #37 (line in Coconut source)
                                    _coconut_match_check_0 = True  #37 (line in Coconut source)

                            if not _coconut_match_check_0:  #37 (line in Coconut source)
                                if not _coconut_match_temp_18:  #37 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut.getattr(This, '__match_args__', ())  # type: _coconut.typing.Any  #37 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_22) is not _coconut.tuple:  #37 (line in Coconut source)
                                        raise _coconut.TypeError("This.__match_args__ must be a tuple")  #37 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_22) < 1:  #37 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'This' only supports %s)" % (_coconut.len(_coconut_match_temp_22),))  #37 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_16, _coconut_match_temp_22[0], _coconut_sentinel)  #37 (line in Coconut source)
                                    if _coconut_match_temp_23 is not _coconut_sentinel:  #37 (line in Coconut source)
                                        _coconut_match_check_0 = True  #37 (line in Coconut source)





            if _coconut_match_check_0:  #37 (line in Coconut source)

                    return nil  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if not TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs_store)  #38 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], That)):  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #38 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_sentinel  #38 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_sentinel  #38 (line in Coconut source)
                    _coconut_match_temp_26 = False  # type: _coconut.bool  #38 (line in Coconut source)
                    func = _coconut_sentinel  #38 (line in Coconut source)
                    y = _coconut_sentinel  #38 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #38 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #38 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_27  #38 (line in Coconut source)
                    _coconut_match_temp_28 = That  #38 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, _coconut_match_temp_28)):  #38 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut.getattr(_coconut_match_temp_28, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_28)  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #38 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #38 (line in Coconut source)
                        if _coconut_match_temp_25:  #38 (line in Coconut source)
                            if TYPE_CHECKING:  #38 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_match_temp_24  #38 (line in Coconut source)
                            else:  #38 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_tuple_getitem(_coconut_match_temp_24, _coconut_all_fields)  #38 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_29) >= 1:  #38 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_29[0]  #38 (line in Coconut source)
                                _coconut_match_temp_30 = (_coconut.len(_coconut_match_temp_29) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_24, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_29) <= _coconut.len(_coconut.getattr(_coconut_match_temp_24, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_24, "_coconut_data_defaults", {}) and _coconut_match_temp_29[i] == _coconut.getattr(_coconut_match_temp_24, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_24, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_24, "__match_args__") else _coconut.len(_coconut_match_temp_29) == 1  #38 (line in Coconut source)
                                if _coconut_match_temp_30:  #38 (line in Coconut source)
                                    _coconut_match_check_0 = True  #38 (line in Coconut source)
                        if _coconut_match_check_0:  #38 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #38 (line in Coconut source)
                                y = _coconut_match_set_name_y  #38 (line in Coconut source)

                    if not _coconut_match_check_0:  #38 (line in Coconut source)
                        if not _coconut_match_temp_25:  #38 (line in Coconut source)
                            if TYPE_CHECKING:  #38 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_24, That)  #38 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_self_match(That, _coconut_match_temp_24)  #38 (line in Coconut source)
                            else:  #38 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_self_match(That, _coconut_match_temp_24)  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                        if _coconut_match_check_0:  #38 (line in Coconut source)
                            _coconut_match_check_0 = False  #38 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #38 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #38 (line in Coconut source)
                                if _coconut_match_temp_26:  #38 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_24  #38 (line in Coconut source)
                                    _coconut_match_check_0 = True  #38 (line in Coconut source)
                                if _coconut_match_check_0:  #38 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #38 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #38 (line in Coconut source)

                            if not _coconut_match_check_0:  #38 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #38 (line in Coconut source)
                                if not _coconut_match_temp_26:  #38 (line in Coconut source)
                                    _coconut_match_temp_31 = _coconut.getattr(That, '__match_args__', ())  # type: _coconut.typing.Any  #38 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_31) is not _coconut.tuple:  #38 (line in Coconut source)
                                        raise _coconut.TypeError("That.__match_args__ must be a tuple")  #38 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_31) < 1:  #38 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'That' only supports %s)" % (_coconut.len(_coconut_match_temp_31),))  #38 (line in Coconut source)
                                    _coconut_match_temp_32 = _coconut.getattr(_coconut_match_temp_24, _coconut_match_temp_31[0], _coconut_sentinel)  #38 (line in Coconut source)
                                    if _coconut_match_temp_32 is not _coconut_sentinel:  #38 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_32  #38 (line in Coconut source)
                                        _coconut_match_check_0 = True  #38 (line in Coconut source)
                                if _coconut_match_check_0:  #38 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #38 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #38 (line in Coconut source)




                if _coconut_match_check_0:  #38 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #38 (line in Coconut source)
                        func = _coconut_match_set_name_func  #38 (line in Coconut source)

            if _coconut_match_check_0:  #38 (line in Coconut source)

                    return fmap(That, func(y))  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], These)):  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #39 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_sentinel  #39 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_sentinel  #39 (line in Coconut source)
                    _coconut_match_temp_35 = False  # type: _coconut.bool  #39 (line in Coconut source)
                    func = _coconut_sentinel  #39 (line in Coconut source)
                    x = _coconut_sentinel  #39 (line in Coconut source)
                    y = _coconut_sentinel  #39 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #39 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_36  #39 (line in Coconut source)
                    _coconut_match_temp_37 = These  #39 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_33, _coconut_match_temp_37)):  #39 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_37, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_37)  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #39 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #39 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #39 (line in Coconut source)
                        if _coconut_match_temp_34:  #39 (line in Coconut source)
                            if TYPE_CHECKING:  #39 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_match_temp_33  #39 (line in Coconut source)
                            else:  #39 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_tuple_getitem(_coconut_match_temp_33, _coconut_all_fields)  #39 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_38) >= 2:  #39 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_38[0]  #39 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_38[1]  #39 (line in Coconut source)
                                _coconut_match_temp_39 = (_coconut.len(_coconut_match_temp_38) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_38) <= _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_33, "_coconut_data_defaults", {}) and _coconut_match_temp_38[i] == _coconut.getattr(_coconut_match_temp_33, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_33, "__match_args__") else _coconut.len(_coconut_match_temp_38) == 2  #39 (line in Coconut source)
                                if _coconut_match_temp_39:  #39 (line in Coconut source)
                                    _coconut_match_check_0 = True  #39 (line in Coconut source)
                        if _coconut_match_check_0:  #39 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #39 (line in Coconut source)
                                x = _coconut_match_set_name_x  #39 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #39 (line in Coconut source)
                                y = _coconut_match_set_name_y  #39 (line in Coconut source)

                    if not _coconut_match_check_0:  #39 (line in Coconut source)
                        if not _coconut_match_temp_34:  #39 (line in Coconut source)
                            if TYPE_CHECKING:  #39 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_33, These)  #39 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_self_match(These, _coconut_match_temp_33)  #39 (line in Coconut source)
                            else:  #39 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_self_match(These, _coconut_match_temp_33)  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                        if _coconut_match_check_0:  #39 (line in Coconut source)
                            _coconut_match_check_0 = False  #39 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #39 (line in Coconut source)
                                if _coconut_match_temp_35:  #39 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'These' only supports 1)")  #39 (line in Coconut source)
                                    _coconut_match_check_0 = True  #39 (line in Coconut source)

                            if not _coconut_match_check_0:  #39 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #39 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #39 (line in Coconut source)
                                if not _coconut_match_temp_35:  #39 (line in Coconut source)
                                    _coconut_match_temp_40 = _coconut.getattr(These, '__match_args__', ())  # type: _coconut.typing.Any  #39 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_40) is not _coconut.tuple:  #39 (line in Coconut source)
                                        raise _coconut.TypeError("These.__match_args__ must be a tuple")  #39 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_40) < 2:  #39 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'These' only supports %s)" % (_coconut.len(_coconut_match_temp_40),))  #39 (line in Coconut source)
                                    _coconut_match_temp_41 = _coconut.getattr(_coconut_match_temp_33, _coconut_match_temp_40[0], _coconut_sentinel)  #39 (line in Coconut source)
                                    _coconut_match_temp_42 = _coconut.getattr(_coconut_match_temp_33, _coconut_match_temp_40[1], _coconut_sentinel)  #39 (line in Coconut source)
                                    if (_coconut_match_temp_41 is not _coconut_sentinel) and (_coconut_match_temp_42 is not _coconut_sentinel):  #39 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_41  #39 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_42  #39 (line in Coconut source)
                                        _coconut_match_check_0 = True  #39 (line in Coconut source)
                                if _coconut_match_check_0:  #39 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #39 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #39 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #39 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #39 (line in Coconut source)




                if _coconut_match_check_0:  #39 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #39 (line in Coconut source)
                        func = _coconut_match_set_name_func  #39 (line in Coconut source)

            if _coconut_match_check_0:  #39 (line in Coconut source)

                    return fmap(_coconut_partial(These, x), func(y))  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], Identity)):  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #40 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_sentinel  #40 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_sentinel  #40 (line in Coconut source)
                    _coconut_match_temp_45 = False  # type: _coconut.bool  #40 (line in Coconut source)
                    func = _coconut_sentinel  #40 (line in Coconut source)
                    x = _coconut_sentinel  #40 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #40 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_46  #40 (line in Coconut source)
                    _coconut_match_temp_47 = Identity  #40 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, _coconut_match_temp_47)):  #40 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut.getattr(_coconut_match_temp_47, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_47)  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    _coconut_match_check_0 = False  #40 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #40 (line in Coconut source)
                        if _coconut_match_temp_44:  #40 (line in Coconut source)
                            if TYPE_CHECKING:  #40 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_temp_43  #40 (line in Coconut source)
                            else:  #40 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_tuple_getitem(_coconut_match_temp_43, _coconut_all_fields)  #40 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_48) >= 1:  #40 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_48[0]  #40 (line in Coconut source)
                                _coconut_match_temp_49 = (_coconut.len(_coconut_match_temp_48) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_48) <= _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {}) and _coconut_match_temp_48[i] == _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_43, "__match_args__") else _coconut.len(_coconut_match_temp_48) == 1  #40 (line in Coconut source)
                                if _coconut_match_temp_49:  #40 (line in Coconut source)
                                    _coconut_match_check_0 = True  #40 (line in Coconut source)
                        if _coconut_match_check_0:  #40 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #40 (line in Coconut source)
                                x = _coconut_match_set_name_x  #40 (line in Coconut source)
# foldr (alignWith cons . func) nil, with each list rebuilt like xs (so
                    if not _coconut_match_check_0:  #40 (line in Coconut source)
                        if not _coconut_match_temp_44:  #40 (line in Coconut source)
                            if TYPE_CHECKING:  #40 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_43, Identity)  #40 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_self_match(Identity, _coconut_match_temp_43)  #40 (line in Coconut source)
                            else:  #40 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_self_match(Identity, _coconut_match_temp_43)  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                        if _coconut_match_check_0:  #40 (line in Coconut source)
                            _coconut_match_check_0 = False  #40 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #40 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #40 (line in Coconut source)
                                if _coconut_match_temp_45:  #40 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_43  #40 (line in Coconut source)
                                    _coconut_match_check_0 = True  #40 (line in Coconut source)
                                if _coconut_match_check_0:  #40 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #40 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #40 (line in Coconut source)

                            if not _coconut_match_check_0:  #40 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #40 (line in Coconut source)
                                if not _coconut_match_temp_45:  #40 (line in Coconut source)
                                    _coconut_match_temp_50 = _coconut.getattr(Identity, '__match_args__', ())  # type: _coconut.typing.Any  #40 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_50) is not _coconut.tuple:  #40 (line in Coconut source)
                                        raise _coconut.TypeError("Identity.__match_args__ must be a tuple")  #40 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_50) < 1:  #40 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Identity' only supports %s)" % (_coconut.len(_coconut_match_temp_50),))  #40 (line in Coconut source)
                                    _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_43, _coconut_match_temp_50[0], _coconut_sentinel)  #40 (line in Coconut source)
                                    if _coconut_match_temp_51 is not _coconut_sentinel:  #40 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_51  #40 (line in Coconut source)
                                        _coconut_match_check_0 = True  #40 (line in Coconut source)
                                if _coconut_match_check_0:  #40 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #40 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #40 (line in Coconut source)




                if _coconut_match_check_0:  #40 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #40 (line in Coconut source)
                        func = _coconut_match_set_name_func  #40 (line in Coconut source)

            if _coconut_match_check_0:  #40 (line in Coconut source)

                    return fmap(Identity, func(x))  #40 (line in Coconut source)

#  strs stay strs, and other iterables become lists)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #43 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                func = _coconut_sentinel  #43 (line in Coconut source)
                xs = _coconut_sentinel  #43 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #43 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #43 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_52  #43 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_53  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #43 (line in Coconut source)
                    func = _coconut_match_set_name_func  #43 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #43 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #43 (line in Coconut source)

            if _coconut_match_check_0:  #43 (line in Coconut source)

                    example = xs if (isinstance)(xs, _Sequence) else []  #44 (line in Coconut source)
                    return fmap(_coconut_partial(rebuild, example), foldr(lambda x, acc: alignWith(_cons, func(x), acc), nil, xs))  #45 (line in Coconut source)



        if _coconut_match_check_0 is False:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def crosswalk:', _coconut_match_args)  #29 (line in Coconut source)




@_coconut_tco  #48 (line in Coconut source)
def sequenceL(xs: T.Any) -> T.Any:  #48 (line in Coconut source)
    """
    sequenceL :: (Crosswalk t, Align f) => t (f a) -> f (t a)
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(crosswalk)(ident, xs)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceL)  #48 (line in Coconut source)


__all__ = ["crosswalk", "sequenceL"]  #55 (line in Coconut source)
