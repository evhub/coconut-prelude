#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4eef103

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Linear/Vector.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.Vector: what can be added, and multiplied by a number.

    V2(1, 2) ^+^ V2(10, 20) == V2(11, 22)
    2 *^ V2(1, 2) == V2(2, 4)
    {"a": 1} ^+^ {"a": 2, "b": 3} == {"a": 3, "b": 3}

That's the vectors here, and also lists and mappings (where what's missing is 0),
functions, Maybe, complex, and Compose and Product of others. For a type of your
own, define __liftU2__(self, func, other), and __liftI2__ if it's different, or be
an Applicative.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



import itertools as _itertools  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #16 (line in Coconut source)

from prelude.base.classes import _is_function  #18 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import liftA2  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import rebuild  #18 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #19 (line in Coconut source)
from prelude.base.foldable import toList  #19 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #22 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #23 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #24 (line in Coconut source)
from prelude.Linear.Internal import E  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Linear.Internal import Vector  # NOQA (re-exported)  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def zero(like: T.Any) -> T.Any:  #28 (line in Coconut source)
        """
    zero :: (Additive f, Num a) => f a
    -- the vector of zeros like another one, or of a type: zero(V2) == V2(0, 0)
    """  #28 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 like', {"like": 'T.Any', "return": 'T.Any'})  #32 (line in Coconut source)
    def zero(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    zero :: (Additive f, Num a) => f a
    -- the vector of zeros like another one, or of a type: zero(V2) == V2(0, 0)
    """  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

        if TYPE_CHECKING:  #28 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #28 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #34 (line in Coconut source)
                like = _coconut_sentinel  #34 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #34 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_0  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                like = _coconut_match_set_name_like  #34 (line in Coconut source)
                if (isinstance)(like, type) and (issubclass)(like, Vector):  #34 (line in Coconut source)

                    return _coconut_tail_call_of(like.__pure__)(0)  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #35 (line in Coconut source)
                v = _coconut_sentinel  #35 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #35 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Vector):  #35 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_1  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                v = _coconut_match_set_name_v  #35 (line in Coconut source)

                return v * 0  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #36 (line in Coconut source)
                like = _coconut_sentinel  #36 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #36 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_2  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                like = _coconut_match_set_name_like  #36 (line in Coconut source)
                if like is list or like is tuple:  #36 (line in Coconut source)

                    return _coconut_tail_call_of(like)()  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut_match_check_0 = False  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #37 (line in Coconut source)
                like = _coconut_sentinel  #37 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #37 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_3  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                like = _coconut_match_set_name_like  #37 (line in Coconut source)
                if like is complex or (isinstance)(like, complex):  #37 (line in Coconut source)

                    return 0j  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #38 (line in Coconut source)
                f = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #38 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_4):  #38 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_4  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                f = _coconut_match_set_name_f  #38 (line in Coconut source)

                return const(0)  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_check_0 = False  #39 (line in Coconut source)
                if not _coconut_match_check_0:  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just):  #39 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)

                if not _coconut_match_check_0:  #39 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Nothing):  #39 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)


            if _coconut_match_check_0:  #39 (line in Coconut source)

                return nothing  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_sentinel  #40 (line in Coconut source)
                xss = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Compose):  #40 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_10[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #40 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(fmap(zero, xss))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #41 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #41 (line in Coconut source)
                xs = _coconut_sentinel  #41 (line in Coconut source)
                ys = _coconut_sentinel  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Pair):  #41 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_12[0]  #41 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_12[1]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #41 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #41 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(zero(xs), zero(ys))  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #42 (line in Coconut source)
                xs = _coconut_sentinel  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #42 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #42 (line in Coconut source)
                if (isinstance)(xs, (_Mapping, list)) or _is_plain_tuple(xs):  #42 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(xs, ())  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #43 (line in Coconut source)
                xs = _coconut_sentinel  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #43 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #43 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(const(0), xs)  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def zero:', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def liftU2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], u: T.Any, v: T.Any) -> T.Any:  #46 (line in Coconut source)
        """
    liftU2 :: Additive f => (a -> a -> a) -> f a -> f a -> f a
    -- does func to what's at each place in both, keeping what's only in one
    """  #46 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('0 func, u, v', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "u": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #50 (line in Coconut source)
    def liftU2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """
    liftU2 :: Additive f => (a -> a -> a) -> f a -> f a -> f a
    -- does func to what's at each place in both, keeping what's only in one
    """  #46 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #46 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #52 (line in Coconut source)
                func = _coconut_sentinel  #52 (line in Coconut source)
                u = _coconut_sentinel  #52 (line in Coconut source)
                v = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #52 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #52 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_15  #52 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_17  #52 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Vector):  #52 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_16  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                func = _coconut_match_set_name_func  #52 (line in Coconut source)
                u = _coconut_match_set_name_u  #52 (line in Coconut source)
                v = _coconut_match_set_name_v  #52 (line in Coconut source)

                return _coconut_tail_call_of(u._zip)(func, v)  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #53 (line in Coconut source)
                func = _coconut_sentinel  #53 (line in Coconut source)
                u = _coconut_sentinel  #53 (line in Coconut source)
                v = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #53 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #53 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #53 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #53 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_19  #53 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_20  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                func = _coconut_match_set_name_func  #53 (line in Coconut source)
                u = _coconut_match_set_name_u  #53 (line in Coconut source)
                v = _coconut_match_set_name_v  #53 (line in Coconut source)
                if (defines)(u, "__liftU2__"):  #53 (line in Coconut source)

                    return _coconut_tail_call_of(method(u, "__liftU2__"))(func, v)  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_1 = False  #53 (line in Coconut source)

        if not _coconut_match_check_1:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #54 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #54 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #54 (line in Coconut source)
                func = _coconut_sentinel  #54 (line in Coconut source)
                u = _coconut_sentinel  #54 (line in Coconut source)
                v = _coconut_sentinel  #54 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #54 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #54 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #54 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_21  #54 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_23  #54 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, _Mapping):  #54 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_22  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                func = _coconut_match_set_name_func  #54 (line in Coconut source)
                u = _coconut_match_set_name_u  #54 (line in Coconut source)
                v = _coconut_match_set_name_v  #54 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(u, {**u, **{k: func(u[k], y) if k in u else y for k, y in v.items()}}.items())  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #56 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #56 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #56 (line in Coconut source)
                func = _coconut_sentinel  #56 (line in Coconut source)
                u = _coconut_sentinel  #56 (line in Coconut source)
                v = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #56 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #56 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #56 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_24  #56 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_25  #56 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_26  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                func = _coconut_match_set_name_func  #56 (line in Coconut source)
                u = _coconut_match_set_name_u  #56 (line in Coconut source)
                v = _coconut_match_set_name_v  #56 (line in Coconut source)
                if (isinstance)(u, list) or _is_plain_tuple(u):  #56 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(u, (  #57 (line in Coconut source)
                        y if x is _missing else x if y is _missing else func(x, y)  #58 (line in Coconut source)
                        for x, y in _itertools.zip_longest(u, v, fillvalue=_missing)))  #59 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_1 = False  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #61 (line in Coconut source)
                v = _coconut_sentinel  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #61 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Nothing):  #61 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_28  #61 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                v = _coconut_match_set_name_v  #61 (line in Coconut source)

                return v  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #62 (line in Coconut source)
                u = _coconut_sentinel  #62 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("u" not in _coconut_match_kwargs):  #62 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_args[1]  #62 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Nothing):  #62 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                u = _coconut_match_set_name_u  #62 (line in Coconut source)

                return u  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #63 (line in Coconut source)
                func = _coconut_sentinel  #63 (line in Coconut source)
                u = _coconut_sentinel  #63 (line in Coconut source)
                v = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #63 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #63 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #63 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_32  #63 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_33  #63 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_34  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                func = _coconut_match_set_name_func  #63 (line in Coconut source)
                u = _coconut_match_set_name_u  #63 (line in Coconut source)
                v = _coconut_match_set_name_v  #63 (line in Coconut source)

                return _coconut_tail_call_of(liftI2)(func, u, v)  #63 (line in Coconut source)



        if _coconut_match_check_1 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftU2:', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




_missing: T.Any = object()  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def liftI2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], u: T.Any, v: T.Any) -> T.Any:  #69 (line in Coconut source)
        """
    liftI2 :: Additive f => (a -> b -> c) -> f a -> f b -> f c
    -- does func to what's at each place that's in both
    """  #69 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('0 func, u, v', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "u": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #73 (line in Coconut source)
    def liftI2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    liftI2 :: Additive f => (a -> b -> c) -> f a -> f b -> f c
    -- does func to what's at each place that's in both
    """  #69 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #69 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
        if not _coconut_match_check_2:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #75 (line in Coconut source)
                func = _coconut_sentinel  #75 (line in Coconut source)
                u = _coconut_sentinel  #75 (line in Coconut source)
                v = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #75 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #75 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #75 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_35  #75 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_37  #75 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_36, Vector):  #75 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_36  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_2 = True  #75 (line in Coconut source)
            if _coconut_match_check_2:  #75 (line in Coconut source)
                func = _coconut_match_set_name_func  #75 (line in Coconut source)
                u = _coconut_match_set_name_u  #75 (line in Coconut source)
                v = _coconut_match_set_name_v  #75 (line in Coconut source)

                return _coconut_tail_call_of(u._zip)(func, v)  #75 (line in Coconut source)

        if not _coconut_match_check_2:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #76 (line in Coconut source)
                func = _coconut_sentinel  #76 (line in Coconut source)
                u = _coconut_sentinel  #76 (line in Coconut source)
                v = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #76 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #76 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #76 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_38  #76 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_39  #76 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_40  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_2 = True  #76 (line in Coconut source)
            if _coconut_match_check_2:  #76 (line in Coconut source)
                func = _coconut_match_set_name_func  #76 (line in Coconut source)
                u = _coconut_match_set_name_u  #76 (line in Coconut source)
                v = _coconut_match_set_name_v  #76 (line in Coconut source)
                if (defines)(u, "__liftI2__"):  #76 (line in Coconut source)

                    return _coconut_tail_call_of(method(u, "__liftI2__"))(func, v)  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_check_2 = False  #76 (line in Coconut source)

        if not _coconut_match_check_2:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #77 (line in Coconut source)
                func = _coconut_sentinel  #77 (line in Coconut source)
                u = _coconut_sentinel  #77 (line in Coconut source)
                v = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #77 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #77 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #77 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_41  #77 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_42  #77 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_43  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_2 = True  #77 (line in Coconut source)
            if _coconut_match_check_2:  #77 (line in Coconut source)
                func = _coconut_match_set_name_func  #77 (line in Coconut source)
                u = _coconut_match_set_name_u  #77 (line in Coconut source)
                v = _coconut_match_set_name_v  #77 (line in Coconut source)
                if (defines)(u, "__liftU2__"):  #77 (line in Coconut source)

                    return _coconut_tail_call_of(method(u, "__liftU2__"))(func, v)  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_2 = False  #77 (line in Coconut source)

        if not _coconut_match_check_2:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #78 (line in Coconut source)
                func = _coconut_sentinel  #78 (line in Coconut source)
                u = _coconut_sentinel  #78 (line in Coconut source)
                v = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #78 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #78 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #78 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_44  #78 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_46  #78 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, _Mapping):  #78 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_45  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_2 = True  #78 (line in Coconut source)
            if _coconut_match_check_2:  #78 (line in Coconut source)
                func = _coconut_match_set_name_func  #78 (line in Coconut source)
                u = _coconut_match_set_name_u  #78 (line in Coconut source)
                v = _coconut_match_set_name_v  #78 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(u, ((k, func(x, v[k])) for k, x in u.items() if k in v))  #78 (line in Coconut source)

        if not _coconut_match_check_2:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #79 (line in Coconut source)
                func = _coconut_sentinel  #79 (line in Coconut source)
                u = _coconut_sentinel  #79 (line in Coconut source)
                v = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #79 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #79 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #79 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_47  #79 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_48  #79 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_49  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)
                func = _coconut_match_set_name_func  #79 (line in Coconut source)
                u = _coconut_match_set_name_u  #79 (line in Coconut source)
                v = _coconut_match_set_name_v  #79 (line in Coconut source)
                if (isinstance)(u, list) or _is_plain_tuple(u):  #79 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(u, map(func, u, v))  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut_match_check_2 = False  #79 (line in Coconut source)

        if not _coconut_match_check_2:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #80 (line in Coconut source)
                func = _coconut_sentinel  #80 (line in Coconut source)
                u = _coconut_sentinel  #80 (line in Coconut source)
                v = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #80 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #80 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_50  #80 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_52  #80 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, complex):  #80 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_51  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_2 = True  #80 (line in Coconut source)
            if _coconut_match_check_2:  #80 (line in Coconut source)
                func = _coconut_match_set_name_func  #80 (line in Coconut source)
                u = _coconut_match_set_name_u  #80 (line in Coconut source)
                v = _coconut_match_set_name_v  #80 (line in Coconut source)

                return _coconut_tail_call_of(complex)(func(u.real, v.real), func(u.imag, v.imag))  #80 (line in Coconut source)

        if not _coconut_match_check_2:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #81 (line in Coconut source)
                func = _coconut_sentinel  #81 (line in Coconut source)
                u = _coconut_sentinel  #81 (line in Coconut source)
                v = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #81 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2]  #81 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_53, Compose)) and (_coconut.isinstance(_coconut_match_temp_54, Compose)):  #81 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_54, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #81 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_55[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_56[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_2 = True  #81 (line in Coconut source)
            if _coconut_match_check_2:  #81 (line in Coconut source)
                func = _coconut_match_set_name_func  #81 (line in Coconut source)
                u = _coconut_match_set_name_u  #81 (line in Coconut source)
                v = _coconut_match_set_name_v  #81 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(liftI2(_coconut_partial(liftI2, func), u, v))  #81 (line in Coconut source)

        if not _coconut_match_check_2:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #82 (line in Coconut source)
                func = _coconut_sentinel  #82 (line in Coconut source)
                u = _coconut_sentinel  #82 (line in Coconut source)
                x = _coconut_sentinel  #82 (line in Coconut source)
                v = _coconut_sentinel  #82 (line in Coconut source)
                y = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #82 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2]  #82 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_57, Pair)) and (_coconut.isinstance(_coconut_match_temp_58, Pair)):  #82 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if (_coconut_match_temp_59 is not None) and (_coconut_match_temp_60 is not None):  #82 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_59[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59[1]  #82 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_60[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_60[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_2 = True  #82 (line in Coconut source)
            if _coconut_match_check_2:  #82 (line in Coconut source)
                func = _coconut_match_set_name_func  #82 (line in Coconut source)
                u = _coconut_match_set_name_u  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                v = _coconut_match_set_name_v  #82 (line in Coconut source)
                y = _coconut_match_set_name_y  #82 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(liftI2(func, u, v), liftI2(func, x, y))  #82 (line in Coconut source)

        if not _coconut_match_check_2:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #83 (line in Coconut source)
                func = _coconut_sentinel  #83 (line in Coconut source)
                u = _coconut_sentinel  #83 (line in Coconut source)
                v = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #83 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #83 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_61  #83 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_62  #83 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_63  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_2 = True  #83 (line in Coconut source)
            if _coconut_match_check_2:  #83 (line in Coconut source)
                func = _coconut_match_set_name_func  #83 (line in Coconut source)
                u = _coconut_match_set_name_u  #83 (line in Coconut source)
                v = _coconut_match_set_name_v  #83 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(func, u, v)  #83 (line in Coconut source)



        if _coconut_match_check_2 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftI2:', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _over(func: _coconut.typing.Callable[[T.Any], T.Any], v: T.Any) -> T.Any:  #86 (line in Coconut source)
        """fmap, which works on the parts of a complex too."""  #86 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('0 func, v', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "v": 'T.Any', "return": 'T.Any'})  #87 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """fmap, which works on the parts of a complex too."""  #86 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #86 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_3:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #89 (line in Coconut source)
                func = _coconut_sentinel  #89 (line in Coconut source)
                v = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #89 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_64  #89 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_65, complex):  #89 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_65  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_3 = True  #89 (line in Coconut source)
            if _coconut_match_check_3:  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)
                v = _coconut_match_set_name_v  #89 (line in Coconut source)

                return _coconut_tail_call_of(complex)(func(v.real), func(v.imag))  #89 (line in Coconut source)

        if not _coconut_match_check_3:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #90 (line in Coconut source)
                func = _coconut_sentinel  #90 (line in Coconut source)
                v = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #90 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #90 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_66  #90 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_67  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_3 = True  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)
                func = _coconut_match_set_name_func  #90 (line in Coconut source)
                v = _coconut_match_set_name_v  #90 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(func, v)  #90 (line in Coconut source)





        if _coconut_match_check_3 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over:', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




@_coconut_tco  #100 (line in Coconut source)
def _coconut_op_U5e_U2b_U5e(u: T.Any, v: T.Any) -> T.Any:  #100 (line in Coconut source)
    """
    (^+^) :: (Additive f, Num a) => f a -> f a -> f a
    -- the sum of two vectors
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_sum)(u, v)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2b_U5e)  #100 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def _sum(u: T.Any, v: T.Any) -> T.Any:  #108 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('0 u, v', {"u": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #109 (line in Coconut source)
    def _sum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #108 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_4:  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #110 (line in Coconut source)
                u = _coconut_sentinel  #110 (line in Coconut source)
                v = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1]  #110 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_68, Compose)) and (_coconut.isinstance(_coconut_match_temp_69, Compose)):  #110 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_68, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_69, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if (_coconut_match_temp_70 is not None) and (_coconut_match_temp_71 is not None):  #110 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_70[0]  #110 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_71[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_4 = True  #110 (line in Coconut source)
            if _coconut_match_check_4:  #110 (line in Coconut source)
                u = _coconut_match_set_name_u  #110 (line in Coconut source)
                v = _coconut_match_set_name_v  #110 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(liftU2(_sum, u, v))  #110 (line in Coconut source)

        if not _coconut_match_check_4:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #111 (line in Coconut source)
                u = _coconut_sentinel  #111 (line in Coconut source)
                x = _coconut_sentinel  #111 (line in Coconut source)
                v = _coconut_sentinel  #111 (line in Coconut source)
                y = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #111 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_72, Pair)) and (_coconut.isinstance(_coconut_match_temp_73, Pair)):  #111 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_72, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if (_coconut_match_temp_74 is not None) and (_coconut_match_temp_75 is not None):  #111 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_74[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_74[1]  #111 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_75[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_75[1]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_4 = True  #111 (line in Coconut source)
            if _coconut_match_check_4:  #111 (line in Coconut source)
                u = _coconut_match_set_name_u  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)
                v = _coconut_match_set_name_v  #111 (line in Coconut source)
                y = _coconut_match_set_name_y  #111 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(_sum(u, v), _sum(x, y))  #111 (line in Coconut source)

        if not _coconut_match_check_4:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #112 (line in Coconut source)
                u = _coconut_sentinel  #112 (line in Coconut source)
                v = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #112 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #112 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_76  #112 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_77  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_4 = True  #112 (line in Coconut source)
            if _coconut_match_check_4:  #112 (line in Coconut source)
                u = _coconut_match_set_name_u  #112 (line in Coconut source)
                v = _coconut_match_set_name_v  #112 (line in Coconut source)

                return _coconut_tail_call_of(liftU2)((_coconut.operator.add), u, v)  #112 (line in Coconut source)



        if _coconut_match_check_4 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sum:', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




@_coconut_tco  #115 (line in Coconut source)
def _coconut_op_U5e_U2d_U5e(u: T.Any, v: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    (^-^) :: (Additive f, Num a) => f a -> f a -> f a
    -- the difference between two vectors
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(_sum)(u, negated(v))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2d_U5e)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _coconut_op_U2a_U5e(a: T.Any, v: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    (*^) :: (Functor f, Num a) => a -> f a -> f a
    -- a vector that's some number of times as long
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: a * x), v)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U5e)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _coconut_op_U5e_U2a(v: T.Any, a: T.Any) -> T.Any:  #131 (line in Coconut source)
    """
    (^*) :: (Functor f, Num a) => f a -> a -> f a
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: x * a), v)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2a)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _coconut_op_U5e_U2f(v: T.Any, a: T.Any) -> T.Any:  #138 (line in Coconut source)
    """
    (^/) :: (Functor f, Fractional a) => f a -> a -> f a
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: x / a), v)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2f)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def negated(v: T.Any) -> T.Any:  #145 (line in Coconut source)
    """
    negated :: (Functor f, Num a) => f a -> f a
    -- the vector of the same length that points the other way
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_over)((_coconut_minus), v)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negated)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def lerp(alpha: T.Any, u: T.Any, v: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    lerp :: (Additive f, Num a) => a -> f a -> f a -> f a
    -- part of the way between two vectors: u for an alpha of 0, and v for 1
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U5e_U2b_U5e))(((_coconut_op_U2a_U5e)((1 - alpha), u)), ((_coconut_op_U2a_U5e)(alpha, v)))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lerp)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def sumV(vs: T.Any) -> T.Any:  #161 (line in Coconut source)
    """
    sumV :: (Foldable f, Additive v, Num a) => f (v a) -> v a
    -- the sum of some vectors. If there aren't any, it's pure(0), which can be
    --  added to a vector.
    """  #166 (line in Coconut source)
    _coconut_where_items_0 = list(toList(vs))  #168 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_rest_0 = _coconut_where_items_0[:1], _coconut_where_items_0[1:]  #169 (line in Coconut source)


    if _coconut_where_first_0:  #167 (line in Coconut source)
        return reduce((_coconut_op_U5e_U2b_U5e), _coconut_where_rest_0, _coconut_where_first_0[0])  #167 (line in Coconut source)
    return _coconut_tail_call_of(pure)(0)  #167 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumV)  #161 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _filled(like: T.Any, items: T.List[T.Any]) -> T.Any:  #172 (line in Coconut source)
    """A structure like another one, with other items, in order."""  #173 (line in Coconut source)
    if (isinstance)(like, Vector):  #174 (line in Coconut source)
        return _coconut_tail_call_of(like._with)(items)  #174 (line in Coconut source)
    return mapAccumL((lambda i, _: (i + 1, items[i])), 0, like)[1]  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #172 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def basis(like: T.Any) -> T.List[T.Any]:  #177 (line in Coconut source)
    """
    basis :: (Additive t, Traversable t, Num a) => [t a]
    -- the vectors along each axis, like another vector, or of a type:
    --  basis(V2) == [V2(1, 0), V2(0, 1)]
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(basisFor)(zero(like))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basis)  #177 (line in Coconut source)


def basisFor(v: T.Any) -> T.List[T.Any]:  #186 (line in Coconut source)
    """
    basisFor :: (Traversable t, Num a) => t b -> [t a]
    -- basis, which also works on a list, or something else that could be any size
    """  #190 (line in Coconut source)
    _coconut_where_places_0 = range(len(list(toList(v))))  #192 (line in Coconut source)


    return [_filled(v, [1 if i == j else 0 for j in _coconut_where_places_0]) for i in _coconut_where_places_0]  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(basisFor)  #186 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def scaled(v: T.Any) -> T.Any:  #195 (line in Coconut source)
    """
    scaled :: (Traversable t, Num a) => t a -> t (t a)
    -- the matrix with v along its diagonal, and 0 everywhere else
    """  #199 (line in Coconut source)
    _coconut_where_items_1 = list(toList(v))  #201 (line in Coconut source)


    return _coconut_tail_call_of(_filled)(v, [_filled(v, [x if i == j else 0 for j, _ in enumerate(_coconut_where_items_1)]) for i, x in enumerate(_coconut_where_items_1)])  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaled)  #195 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def unit(like: T.Any, place: T.Any) -> T.Any:  #204 (line in Coconut source)
    """
    unit :: (Additive t, Num a) => ASetter' (t a) a -> t a
    -- the vector with 1 in one place, given by its lens: unit(V2, _y) == V2(0, 1)
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(set)(place, 1, zero(like))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unit)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def outer(u: T.Any, v: T.Any) -> T.Any:  #212 (line in Coconut source)
    """
    outer :: (Functor f, Functor g, Num a) => f a -> g a -> f (g a)
    -- the matrix of the product of each element of u with each of v
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: (_coconut_op_U2a_U5e)(x, v)), u)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer)  #212 (line in Coconut source)


__all__ = [  #220 (line in Coconut source)
    "E",  #221 (line in Coconut source)
    "zero",  #222 (line in Coconut source)
    "liftU2",  #223 (line in Coconut source)
    "liftI2",  #224 (line in Coconut source)
    "negated",  #225 (line in Coconut source)
    "lerp",  #226 (line in Coconut source)
    "sumV",  #227 (line in Coconut source)
    "basis",  #228 (line in Coconut source)
    "basisFor",  #229 (line in Coconut source)
    "scaled",  #230 (line in Coconut source)
    "unit",  #231 (line in Coconut source)
    "outer", "_coconut_op_U5e_U2b_U5e", "_coconut_op_U5e_U2d_U5e", "_coconut_op_U2a_U5e", "_coconut_op_U5e_U2a", "_coconut_op_U5e_U2f"]  #232 (line in Coconut source)
