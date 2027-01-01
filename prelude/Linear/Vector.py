#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1187e767

# Compiled with Coconut version 3.4.0-post_dev141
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import itertools as _itertools  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #16 (line in Coconut source)

from prelude.base.classes import _is_function  #18 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import liftA2  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import rebuild  #18 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #26 (line in Coconut source)
from prelude.base.foldable import toList  #26 (line in Coconut source)
from prelude.base.instances import defines  #27 (line in Coconut source)
from prelude.base.instances import method  #27 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Nothing  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #29 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #30 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #31 (line in Coconut source)
from prelude.Linear.Internal import E  #32 (line in Coconut source)
from prelude.Linear.Internal import Vector  #32 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def zero(like: T.Any) -> T.Any:  #35 (line in Coconut source)
        """
    zero :: (Additive f, Num a) => f a
    -- the vector of zeros like another one, or of a type: zero(V2) == V2(0, 0)
    """  #35 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_like_0 = like  #41 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_like_0, type) and (issubclass)(_coconut_case_like_0, Vector):  #41 (line in Coconut source)
            return _coconut_case_like_0.__pure__(0)  #41 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #42 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_0):  #42 (line in Coconut source)
            v = like  #42 (line in Coconut source)
            return v * 0  #42 (line in Coconut source)
        _coconut_case_like_1 = _coconut_sentinel  #43 (line in Coconut source)
        if _coconut_case_like_1 is list or _coconut_case_like_1 is tuple:  #43 (line in Coconut source)
            return _coconut_case_like_1()  #43 (line in Coconut source)
        _coconut_case_like_2 = _coconut_sentinel  #44 (line in Coconut source)
        if _coconut_case_like_2 is complex or (_coconut.isinstance)(_coconut_case_like_2, complex):  #44 (line in Coconut source)
            return 0j  #44 (line in Coconut source)
        _coconut_case_item_0 = like  #45 (line in Coconut source)
        if _coconut.bool():  #45 (line in Coconut source)
            f = _coconut_sentinel  #45 (line in Coconut source)
            return const(0)  #45 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #46 (line in Coconut source)
        if (_coconut.isinstance(like, Just) or _coconut.is_instance(like, _coconut_case_instance_1)):  #46 (line in Coconut source)
            return nothing  #46 (line in Coconut source)
        if _coconut.isinstance(like, Compose):  #47 (line in Coconut source)
            xss = _coconut_sentinel  #47 (line in Coconut source)
            return Compose(fmap(zero, xss))  #47 (line in Coconut source)
        if _coconut.isinstance(like, Pair):  #48 (line in Coconut source)
            _coconut_case_xs_0 = ys = _coconut_sentinel  #48 (line in Coconut source)
            return Pair(zero(_coconut_case_xs_0), zero(ys))  #48 (line in Coconut source)
        _coconut_case_xs_1 = like  #49 (line in Coconut source)
        if (isinstance)(_coconut_case_xs_1, (_Mapping, list)) or _is_plain_tuple(_coconut_case_xs_1):  #49 (line in Coconut source)
            return rebuild(_coconut_case_xs_1, ())  #49 (line in Coconut source)
        _coconut_case_xs_2 = like  #50 (line in Coconut source)
        return fmap(const(0), _coconut_case_xs_2)  #50 (line in Coconut source)


else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('0 like', {"like": 'T.Any', "return": 'T.Any'})  #35 (line in Coconut source)
    def zero(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """
    zero :: (Additive f, Num a) => f a
    -- the vector of zeros like another one, or of a type: zero(V2) == V2(0, 0)
    """  #35 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #41 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_0  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                like = _coconut_match_set_name_like  #41 (line in Coconut source)
                if (_coconut.isinstance)(like, type) and (issubclass)(like, Vector):  #41 (line in Coconut source)

                    return _coconut_tail_call_of(like.__pure__)(0)  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #42 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Vector):  #42 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_1  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                v = _coconut_match_set_name_v  #42 (line in Coconut source)

                return v * 0  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #43 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_2  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                like = _coconut_match_set_name_like  #43 (line in Coconut source)
                if like is list or like is tuple:  #43 (line in Coconut source)

                    return _coconut_tail_call_of(like)()  #43 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut_match_check_0 = False  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #44 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_3  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                like = _coconut_match_set_name_like  #44 (line in Coconut source)
                if like is complex or (_coconut.isinstance)(like, complex):  #44 (line in Coconut source)

                    return 0j  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #45 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_4):  #45 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_4  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                f = _coconut_match_set_name_f  #45 (line in Coconut source)

                return const(0)  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 1:  #46 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_check_0 = False  #46 (line in Coconut source)
                if not _coconut_match_check_0:  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #46 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)

                if not _coconut_match_check_0:  #46 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #46 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)

            if _coconut_match_check_0:  #46 (line in Coconut source)

                return nothing  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose)):  #47 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_10[0]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #47 (line in Coconut source)
                        _coconut_match_check_0 = None  #47 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Compose, 'Compose', 1, ())  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #47 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(fmap(zero, xss))  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair)):  #48 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_12[0]  #48 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_12[1]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #48 (line in Coconut source)
                        _coconut_match_check_0 = None  #48 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Pair, 'Pair', 2, ())  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #48 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #48 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(zero(xs), zero(ys))  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #49 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #49 (line in Coconut source)
                if (isinstance)(xs, (_Mapping, list)) or _is_plain_tuple(xs):  #49 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(xs, ())  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #50 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #50 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(const(0), xs)  #50 (line in Coconut source)



        if not _coconut_match_check_0:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def zero', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #35 (line in Coconut source)




if TYPE_CHECKING:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def liftU2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], u: T.Any, v: T.Any) -> T.Any:  #53 (line in Coconut source)
        """
    liftU2 :: Additive f => (a -> a -> a) -> f a -> f a -> f a
    -- does func to what's at each place in both, keeping what's only in one
    """  #53 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(u, _coconut_case_instance_2):  #59 (line in Coconut source)
            _coconut_case_u_0 = u  #59 (line in Coconut source)
            return _coconut_case_u_0._zip(func, v)  #59 (line in Coconut source)
        _coconut_case_u_1 = u  #60 (line in Coconut source)
        _coconut_case_v_0 = v  #60 (line in Coconut source)
        if (defines)(_coconut_case_u_1, "__liftU2__"):  #60 (line in Coconut source)
            return method(_coconut_case_u_1, "__liftU2__")(func, _coconut_case_v_0)  #60 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #61 (line in Coconut source)
        if _coconut.is_instance(u, _coconut_case_instance_3):  #61 (line in Coconut source)
            _coconut_case_u_2 = _coconut_sentinel  #61 (line in Coconut source)
            return rebuild(  #62 (line in Coconut source)
                _coconut_case_u_2, {**_coconut_case_u_2, **{k: func(_coconut_case_u_2[k], y) if k in _coconut_case_u_2 else y for k, y in v.items()}}.items())  #63 (line in Coconut source)
        _coconut_case_u_3 = _coconut_sentinel  #65 (line in Coconut source)
        _coconut_case_v_1 = v  #65 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_u_3, list) or _is_plain_tuple(_coconut_case_u_3):  #65 (line in Coconut source)
            return rebuild(_coconut_case_u_3, (  #66 (line in Coconut source)
                y if x is _missing else x if y is _missing else func(x, y)  #67 (line in Coconut source)
                for x, y in _itertools.zip_longest(_coconut_case_u_3, _coconut_case_v_1, fillvalue=_missing)))  #68 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #70 (line in Coconut source)
        if _coconut.is_instance(u, _coconut_case_instance_4):  #70 (line in Coconut source)
            return v  #70 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #71 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_5):  #71 (line in Coconut source)
            _coconut_case_u_4 = _coconut_sentinel  #71 (line in Coconut source)
            return _coconut_case_u_4  #71 (line in Coconut source)
        _coconut_case_u_5 = _coconut_sentinel  #72 (line in Coconut source)
        return liftI2(func, _coconut_case_u_5, v)  #72 (line in Coconut source)


else:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    @_coconut_match_params('0 func, u, v', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "u": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #53 (line in Coconut source)
    def liftU2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """
    liftU2 :: Additive f => (a -> a -> a) -> f a -> f a -> f a
    -- does func to what's at each place in both, keeping what's only in one
    """  #53 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #59 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #59 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #59 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_15  #59 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_17  #59 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Vector):  #59 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_16  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                func = _coconut_match_set_name_func  #59 (line in Coconut source)
                u = _coconut_match_set_name_u  #59 (line in Coconut source)
                v = _coconut_match_set_name_v  #59 (line in Coconut source)

                return _coconut_tail_call_of(u._zip)(func, v)  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #60 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #60 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #60 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #60 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_19  #60 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_20  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                func = _coconut_match_set_name_func  #60 (line in Coconut source)
                u = _coconut_match_set_name_u  #60 (line in Coconut source)
                v = _coconut_match_set_name_v  #60 (line in Coconut source)
                if (defines)(u, "__liftU2__"):  #60 (line in Coconut source)

                    return _coconut_tail_call_of(method(u, "__liftU2__"))(func, v)  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_1 = False  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #61 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #61 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #61 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_21  #61 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_23  #61 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, _Mapping):  #61 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_22  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                func = _coconut_match_set_name_func  #61 (line in Coconut source)
                u = _coconut_match_set_name_u  #61 (line in Coconut source)
                v = _coconut_match_set_name_v  #61 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(  #62 (line in Coconut source)
                    u, {**u, **{k: func(u[k], y) if k in u else y for k, y in v.items()}}.items())  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #65 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #65 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_24  #65 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_25  #65 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_26  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                func = _coconut_match_set_name_func  #65 (line in Coconut source)
                u = _coconut_match_set_name_u  #65 (line in Coconut source)
                v = _coconut_match_set_name_v  #65 (line in Coconut source)
                if (_coconut.isinstance)(u, list) or _is_plain_tuple(u):  #65 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(u, (  #66 (line in Coconut source)
                        y if x is _missing else x if y is _missing else func(x, y)  #67 (line in Coconut source)
                        for x, y in _itertools.zip_longest(u, v, fillvalue=_missing)))  #68 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut_match_check_1 = False  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #70 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #70 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_28  #70 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_1 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #70 (line in Coconut source)
                        _coconut_match_check_1 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, Nothing, 'Nothing', 0, ())  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                v = _coconut_match_set_name_v  #70 (line in Coconut source)

                return v  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("u" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_args[1]  #71 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #71 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_1 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #71 (line in Coconut source)
                        _coconut_match_check_1 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, Nothing, 'Nothing', 0, ())  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                u = _coconut_match_set_name_u  #71 (line in Coconut source)

                return u  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #72 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #72 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #72 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_32  #72 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_33  #72 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_34  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                func = _coconut_match_set_name_func  #72 (line in Coconut source)
                u = _coconut_match_set_name_u  #72 (line in Coconut source)
                v = _coconut_match_set_name_v  #72 (line in Coconut source)

                return _coconut_tail_call_of(liftI2)(func, u, v)  #72 (line in Coconut source)



        if not _coconut_match_check_1:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftU2', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #53 (line in Coconut source)




_missing: T.Any = object()  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def liftI2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], u: T.Any, v: T.Any) -> T.Any:  #78 (line in Coconut source)
        """
    liftI2 :: Additive f => (a -> b -> c) -> f a -> f b -> f c
    -- does func to what's at each place that's in both
    """  #78 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(u, _coconut_case_instance_6):  #84 (line in Coconut source)
            _coconut_case_u_6 = u  #84 (line in Coconut source)
            return _coconut_case_u_6._zip(func, v)  #84 (line in Coconut source)
        _coconut_case_u_7 = u  #85 (line in Coconut source)
        _coconut_case_v_2 = v  #85 (line in Coconut source)
        if (defines)(_coconut_case_u_7, "__liftI2__"):  #85 (line in Coconut source)
            return method(_coconut_case_u_7, "__liftI2__")(func, _coconut_case_v_2)  #85 (line in Coconut source)
        _coconut_case_u_8 = _coconut_sentinel  #86 (line in Coconut source)
        _coconut_case_v_3 = v  #86 (line in Coconut source)
        if (defines)(_coconut_case_u_8, "__liftU2__"):  #86 (line in Coconut source)
            return method(_coconut_case_u_8, "__liftU2__")(func, _coconut_case_v_3)  #86 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        if _coconut.is_instance(u, _coconut_case_instance_7):  #87 (line in Coconut source)
            _coconut_case_u_9 = _coconut_sentinel  #87 (line in Coconut source)
            return rebuild(  #87 (line in Coconut source)
                _coconut_case_u_9, ((k, func(x, v[k])) for k, x in _coconut_case_u_9.items() if k in v))  #88 (line in Coconut source)
        _coconut_case_u_10 = _coconut_sentinel  #90 (line in Coconut source)
        _coconut_case_v_4 = v  #90 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_u_10, list) or _is_plain_tuple(_coconut_case_u_10):  #94 (line in Coconut source)
            return rebuild(_coconut_case_u_10, map(func, _coconut_case_u_10, _coconut_case_v_4))  #95 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.is_instance(u, _coconut_case_instance_8):  #96 (line in Coconut source)
            _coconut_case_u_11 = _coconut_sentinel  #96 (line in Coconut source)
            return complex(  #96 (line in Coconut source)
                func(_coconut_case_u_11.real, v.real), func(_coconut_case_u_11.imag, v.imag))  #97 (line in Coconut source)
        _coconut_case_item_1 = u  #99 (line in Coconut source)
        _coconut_case_item_2 = v  #99 (line in Coconut source)
        if _coconut.bool():  #99 (line in Coconut source)
            _coconut_case_u_12 = _coconut_sentinel  #99 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Compose)  #99 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Compose)  #99 (line in Coconut source)
            _coconut_case_v_5 = _coconut.data_fields_tuple(_coconut.fields_of(Compose)(_coconut_case_item_2))[0]  #99 (line in Coconut source)
            return Compose(liftI2(_coconut_partial(liftI2, func), _coconut_case_u_12, _coconut_case_v_5))  #99 (line in Coconut source)
        _coconut_case_item_3 = u  #100 (line in Coconut source)
        _coconut_case_item_4 = v  #100 (line in Coconut source)
        if _coconut.bool():  #100 (line in Coconut source)
            _coconut_case_u_13 = _coconut_case_x_0 = _coconut_sentinel  #100 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Pair)  #100 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Pair)  #100 (line in Coconut source)
            _coconut_case_v_6 = _coconut.data_fields_tuple(_coconut.fields_of(Pair)(_coconut_case_item_4))[0]  #100 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Pair)(_coconut_case_item_4))[1]  #100 (line in Coconut source)
            return Pair(liftI2(func, _coconut_case_u_13, _coconut_case_v_6), liftI2(func, _coconut_case_x_0, y))  #100 (line in Coconut source)
        _coconut_case_u_14 = _coconut_case_v_7 = _coconut_sentinel  #101 (line in Coconut source)
        return liftA2(func, _coconut_case_u_14, _coconut_case_v_7)  #101 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 func, u, v', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "u": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #78 (line in Coconut source)
    def liftI2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    liftI2 :: Additive f => (a -> b -> c) -> f a -> f b -> f c
    -- does func to what's at each place that's in both
    """  #78 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
        if not _coconut_match_check_2:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #84 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #84 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_35  #84 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_37  #84 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_36, Vector):  #84 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_36  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_2 = True  #84 (line in Coconut source)
            if _coconut_match_check_2:  #84 (line in Coconut source)
                func = _coconut_match_set_name_func  #84 (line in Coconut source)
                u = _coconut_match_set_name_u  #84 (line in Coconut source)
                v = _coconut_match_set_name_v  #84 (line in Coconut source)

                return _coconut_tail_call_of(u._zip)(func, v)  #84 (line in Coconut source)

        if not _coconut_match_check_2:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #85 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #85 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #85 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_38  #85 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_39  #85 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_40  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_2 = True  #85 (line in Coconut source)
            if _coconut_match_check_2:  #85 (line in Coconut source)
                func = _coconut_match_set_name_func  #85 (line in Coconut source)
                u = _coconut_match_set_name_u  #85 (line in Coconut source)
                v = _coconut_match_set_name_v  #85 (line in Coconut source)
                if (defines)(u, "__liftI2__"):  #85 (line in Coconut source)

                    return _coconut_tail_call_of(method(u, "__liftI2__"))(func, v)  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_2 = False  #85 (line in Coconut source)

        if not _coconut_match_check_2:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #86 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #86 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #86 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_41  #86 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_42  #86 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_43  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_2 = True  #86 (line in Coconut source)
            if _coconut_match_check_2:  #86 (line in Coconut source)
                func = _coconut_match_set_name_func  #86 (line in Coconut source)
                u = _coconut_match_set_name_u  #86 (line in Coconut source)
                v = _coconut_match_set_name_v  #86 (line in Coconut source)
                if (defines)(u, "__liftU2__"):  #86 (line in Coconut source)

                    return _coconut_tail_call_of(method(u, "__liftU2__"))(func, v)  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut_match_check_2 = False  #86 (line in Coconut source)

        if not _coconut_match_check_2:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #87 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #87 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_44  #87 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_46  #87 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, _Mapping):  #87 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_45  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_2 = True  #87 (line in Coconut source)
            if _coconut_match_check_2:  #87 (line in Coconut source)
                func = _coconut_match_set_name_func  #87 (line in Coconut source)
                u = _coconut_match_set_name_u  #87 (line in Coconut source)
                v = _coconut_match_set_name_v  #87 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(  #87 (line in Coconut source)
                    u, ((k, func(x, v[k])) for k, x in u.items() if k in v))  #88 (line in Coconut source)

        if not _coconut_match_check_2:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #90 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #90 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #90 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_47  #90 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_48  #90 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_49  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_2 = True  #90 (line in Coconut source)
            if _coconut_match_check_2:  #90 (line in Coconut source)
                func = _coconut_match_set_name_func  #90 (line in Coconut source)
                u = _coconut_match_set_name_u  #90 (line in Coconut source)
                v = _coconut_match_set_name_v  #90 (line in Coconut source)
                if (_coconut.isinstance)(u, list) or _is_plain_tuple(u):  #94 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(u, map(func, u, v))  #95 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_2 = False  #90 (line in Coconut source)

        if not _coconut_match_check_2:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #96 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #96 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #96 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_50  #96 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_52  #96 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_51, complex):  #96 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_51  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_2 = True  #96 (line in Coconut source)
            if _coconut_match_check_2:  #96 (line in Coconut source)
                func = _coconut_match_set_name_func  #96 (line in Coconut source)
                u = _coconut_match_set_name_u  #96 (line in Coconut source)
                v = _coconut_match_set_name_v  #96 (line in Coconut source)

                return _coconut_tail_call_of(complex)(  #96 (line in Coconut source)
                    func(u.real, v.real), func(u.imag, v.imag))  #97 (line in Coconut source)

        if not _coconut_match_check_2:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #99 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2]  #99 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_53, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose))) and (_coconut.isinstance(_coconut_match_temp_54, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose))):  #99 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_54, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #99 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_55[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_56[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_2 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #99 (line in Coconut source)
                        _coconut_match_check_2 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_53, Compose, 'Compose', 1, ())  #99 (line in Coconut source)
            if _coconut_match_check_2:  #99 (line in Coconut source)
                func = _coconut_match_set_name_func  #99 (line in Coconut source)
                u = _coconut_match_set_name_u  #99 (line in Coconut source)
                v = _coconut_match_set_name_v  #99 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(liftI2(_coconut_partial(liftI2, func), u, v))  #99 (line in Coconut source)

        if not _coconut_match_check_2:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #100 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2]  #100 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_57, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair))) and (_coconut.isinstance(_coconut_match_temp_58, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair))):  #100 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if (_coconut_match_temp_59 is not None) and (_coconut_match_temp_60 is not None):  #100 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_59[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59[1]  #100 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_60[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_60[1]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_2 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #100 (line in Coconut source)
                        _coconut_match_check_2 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_57, Pair, 'Pair', 2, ())  #100 (line in Coconut source)
            if _coconut_match_check_2:  #100 (line in Coconut source)
                func = _coconut_match_set_name_func  #100 (line in Coconut source)
                u = _coconut_match_set_name_u  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
                v = _coconut_match_set_name_v  #100 (line in Coconut source)
                y = _coconut_match_set_name_y  #100 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(liftI2(func, u, v), liftI2(func, x, y))  #100 (line in Coconut source)

        if not _coconut_match_check_2:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #101 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #101 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #101 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_61  #101 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_62  #101 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_63  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_2 = True  #101 (line in Coconut source)
            if _coconut_match_check_2:  #101 (line in Coconut source)
                func = _coconut_match_set_name_func  #101 (line in Coconut source)
                u = _coconut_match_set_name_u  #101 (line in Coconut source)
                v = _coconut_match_set_name_v  #101 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(func, u, v)  #101 (line in Coconut source)



        if not _coconut_match_check_2:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftI2', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #78 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _over(func: _coconut.typing.Callable[[T.Any], T.Any], v: T.Any) -> T.Any:  #104 (line in Coconut source)
        """fmap, which works on the parts of a complex too."""  #104 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_9):  #107 (line in Coconut source)
            _coconut_case_v_8 = v  #107 (line in Coconut source)
            return complex(func(_coconut_case_v_8.real), func(_coconut_case_v_8.imag))  #107 (line in Coconut source)
        return fmap(func, v)  #108 (line in Coconut source)




else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 func, v', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "v": 'T.Any', "return": 'T.Any'})  #104 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """fmap, which works on the parts of a complex too."""  #104 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_3:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #107 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #107 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_64  #107 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_65, complex):  #107 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_65  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_3 = True  #107 (line in Coconut source)
            if _coconut_match_check_3:  #107 (line in Coconut source)
                func = _coconut_match_set_name_func  #107 (line in Coconut source)
                v = _coconut_match_set_name_v  #107 (line in Coconut source)

                return _coconut_tail_call_of(complex)(func(v.real), func(v.imag))  #107 (line in Coconut source)

        if not _coconut_match_check_3:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #108 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #108 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_66  #108 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_67  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_3 = True  #108 (line in Coconut source)
            if _coconut_match_check_3:  #108 (line in Coconut source)
                func = _coconut_match_set_name_func  #108 (line in Coconut source)
                v = _coconut_match_set_name_v  #108 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(func, v)  #108 (line in Coconut source)





        if _coconut_match_check_3 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




@_coconut_tco  #118 (line in Coconut source)
def _coconut_op_U5e_U2b_U5e(u: T.Any, v: T.Any) -> T.Any:  #118 (line in Coconut source)
    """
    (^+^) :: (Additive f, Num a) => f a -> f a -> f a
    -- the sum of two vectors
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(_sum)(u, v)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2b_U5e)  #118 (line in Coconut source)


if TYPE_CHECKING:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def _sum(u: T.Any, v: T.Any) -> T.Any:  #126 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_item_5 = u  #128 (line in Coconut source)
        _coconut_case_item_6 = v  #128 (line in Coconut source)
        if _coconut.bool():  #128 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Compose)  #128 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Compose)  #128 (line in Coconut source)
            _coconut_case_u_15 = _coconut.data_fields_tuple(_coconut.fields_of(Compose)(_coconut_case_item_5))[0]  #128 (line in Coconut source)
            _coconut_case_v_9 = _coconut.data_fields_tuple(_coconut.fields_of(Compose)(_coconut_case_item_6))[0]  #128 (line in Coconut source)
            return Compose(liftU2(_sum, _coconut_case_u_15, _coconut_case_v_9))  #128 (line in Coconut source)
        _coconut_case_item_7 = u  #129 (line in Coconut source)
        _coconut_case_item_8 = v  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Pair)  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Pair)  #129 (line in Coconut source)
            _coconut_case_u_16 = _coconut.data_fields_tuple(_coconut.fields_of(Pair)(_coconut_case_item_7))[0]  #129 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Pair)(_coconut_case_item_7))[1]  #129 (line in Coconut source)
            _coconut_case_v_10 = _coconut.data_fields_tuple(_coconut.fields_of(Pair)(_coconut_case_item_8))[0]  #129 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Pair)(_coconut_case_item_8))[1]  #129 (line in Coconut source)
            return Pair(_sum(_coconut_case_u_16, _coconut_case_v_10), _sum(x, y))  #129 (line in Coconut source)
        _coconut_case_u_17 = _coconut_case_v_11 = _coconut_sentinel  #130 (line in Coconut source)
        return liftU2((_coconut.operator.add), _coconut_case_u_17, _coconut_case_v_11)  #130 (line in Coconut source)


else:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    @_coconut_match_params('0 u, v', {"u": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #126 (line in Coconut source)
    def _sum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        if not _coconut_match_check_4:  #128 (line in Coconut source)
            if _coconut_match_args_len == 2:  #128 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1]  #128 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_68, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose))) and (_coconut.isinstance(_coconut_match_temp_69, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose))):  #128 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_68, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_69, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if (_coconut_match_temp_70 is not None) and (_coconut_match_temp_71 is not None):  #128 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_70[0]  #128 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_71[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_4 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_70 is None:  #128 (line in Coconut source)
                        _coconut_match_check_4 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_68, Compose, 'Compose', 1, ())  #128 (line in Coconut source)
            if _coconut_match_check_4:  #128 (line in Coconut source)
                u = _coconut_match_set_name_u  #128 (line in Coconut source)
                v = _coconut_match_set_name_v  #128 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(liftU2(_sum, u, v))  #128 (line in Coconut source)

        if not _coconut_match_check_4:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2:  #129 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #129 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_72, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair))) and (_coconut.isinstance(_coconut_match_temp_73, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair))):  #129 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_72, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if (_coconut_match_temp_74 is not None) and (_coconut_match_temp_75 is not None):  #129 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_74[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_74[1]  #129 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_75[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_75[1]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_4 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_74 is None:  #129 (line in Coconut source)
                        _coconut_match_check_4 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_72, Pair, 'Pair', 2, ())  #129 (line in Coconut source)
            if _coconut_match_check_4:  #129 (line in Coconut source)
                u = _coconut_match_set_name_u  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)
                v = _coconut_match_set_name_v  #129 (line in Coconut source)
                y = _coconut_match_set_name_y  #129 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(_sum(u, v), _sum(x, y))  #129 (line in Coconut source)

        if not _coconut_match_check_4:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #130 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #130 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_76  #130 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_77  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_4 = True  #130 (line in Coconut source)
            if _coconut_match_check_4:  #130 (line in Coconut source)
                u = _coconut_match_set_name_u  #130 (line in Coconut source)
                v = _coconut_match_set_name_v  #130 (line in Coconut source)

                return _coconut_tail_call_of(liftU2)((_coconut.operator.add), u, v)  #130 (line in Coconut source)



        if not _coconut_match_check_4:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sum', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #126 (line in Coconut source)




@_coconut_tco  #133 (line in Coconut source)
def _coconut_op_U5e_U2d_U5e(u: T.Any, v: T.Any) -> T.Any:  #133 (line in Coconut source)
    """
    (^-^) :: (Additive f, Num a) => f a -> f a -> f a
    -- the difference between two vectors
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_sum)(u, negated(v))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2d_U5e)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _coconut_op_U2a_U5e(a: T.Any, v: T.Any) -> T.Any:  #141 (line in Coconut source)
    """
    (*^) :: (Functor f, Num a) => a -> f a -> f a
    -- a vector that's some number of times as long
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: a * x), v)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U5e)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _coconut_op_U5e_U2a(v: T.Any, a: T.Any) -> T.Any:  #149 (line in Coconut source)
    """
    (^*) :: (Functor f, Num a) => f a -> a -> f a
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: x * a), v)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2a)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _coconut_op_U5e_U2f(v: T.Any, a: T.Any) -> T.Any:  #156 (line in Coconut source)
    """
    (^/) :: (Functor f, Fractional a) => f a -> a -> f a
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: x / a), v)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2f)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def negated(v: T.Any) -> T.Any:  #163 (line in Coconut source)
    """
    negated :: (Functor f, Num a) => f a -> f a
    -- the vector of the same length that points the other way
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_over)((_coconut_minus), v)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negated)  #163 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def lerp(alpha: T.Any, u: T.Any, v: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    lerp :: (Additive f, Num a) => a -> f a -> f a -> f a
    -- part of the way between two vectors: u for an alpha of 0, and v for 1
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U5e_U2b_U5e))(((_coconut_op_U2a_U5e)((1 - alpha), u)), ((_coconut_op_U2a_U5e)(alpha, v)))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lerp)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def sumV(vs: T.Any) -> T.Any:  #179 (line in Coconut source)
    """
    sumV :: (Foldable f, Additive v, Num a) => f (v a) -> v a
    -- the sum of some vectors. If there aren't any, it's pure(0), which can be
    --  added to a vector.
    """  #184 (line in Coconut source)
    _coconut_where_items_0 = list(toList(vs))  #186 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_rest_0 = _coconut_where_items_0[:1], _coconut_where_items_0[1:]  #187 (line in Coconut source)


    if _coconut_where_first_0:  #185 (line in Coconut source)
        return reduce((_coconut_op_U5e_U2b_U5e), _coconut_where_rest_0, _coconut_where_first_0[0])  #185 (line in Coconut source)
    return _coconut_tail_call_of(pure)(0)  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumV)  #179 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _filled(like: T.Any, items: T.List[T.Any]) -> T.Any:  #190 (line in Coconut source)
    """A structure like another one, with other items, in order."""  #191 (line in Coconut source)
    if (isinstance)(like, Vector):  #194 (line in Coconut source)
        return _coconut_tail_call_of(like._with)(items)  #193 (line in Coconut source)
    return mapAccumL((lambda i, _: (i + 1, items[i])), 0, like)[1]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #190 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def basis(like: T.Any) -> T.List[T.Any]:  #199 (line in Coconut source)
    """
    basis :: (Additive t, Traversable t, Num a) => [t a]
    -- the vectors along each axis, like another vector, or of a type:
    --  basis(V2) == [V2(1, 0), V2(0, 1)]
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(basisFor)(zero(like))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basis)  #199 (line in Coconut source)


def basisFor(v: T.Any) -> T.List[T.Any]:  #208 (line in Coconut source)
    """
    basisFor :: (Traversable t, Num a) => t b -> [t a]
    -- basis, which also works on a list, or something else that could be any size
    """  #212 (line in Coconut source)
    _coconut_where_places_0 = range(len(list(toList(v))))  #214 (line in Coconut source)


    return [_filled(v, [1 if i == j else 0 for j in _coconut_where_places_0]) for i in _coconut_where_places_0]  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(basisFor)  #208 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def scaled(v: T.Any) -> T.Any:  #217 (line in Coconut source)
    """
    scaled :: (Traversable t, Num a) => t a -> t (t a)
    -- the matrix with v along its diagonal, and 0 everywhere else
    """  #221 (line in Coconut source)
    _coconut_where_items_1 = list(toList(v))  #229 (line in Coconut source)


    return _coconut_tail_call_of(_filled)(  #222 (line in Coconut source)
        v, [  #223 (line in Coconut source)
            _filled(v, [x if i == j else 0 for j, _ in enumerate(_coconut_where_items_1)])  #225 (line in Coconut source)
            for i, x in enumerate(_coconut_where_items_1)])  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaled)  #217 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def unit(like: T.Any, place: T.Any) -> T.Any:  #232 (line in Coconut source)
    """
    unit :: (Additive t, Num a) => ASetter' (t a) a -> t a
    -- the vector with 1 in one place, given by its lens: unit(V2, _y) == V2(0, 1)
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(set)(place, 1, zero(like))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unit)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def outer(u: T.Any, v: T.Any) -> T.Any:  #240 (line in Coconut source)
    """
    outer :: (Functor f, Functor g, Num a) => f a -> g a -> f (g a)
    -- the matrix of the product of each element of u with each of v
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: (_coconut_op_U2a_U5e)(x, v)), u)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer)  #240 (line in Coconut source)


__all__ = [  #248 (line in Coconut source)
    "E",  #249 (line in Coconut source)
    "zero",  #250 (line in Coconut source)
    "liftU2",  #251 (line in Coconut source)
    "liftI2",  #252 (line in Coconut source)
    "negated",  #253 (line in Coconut source)
    "lerp",  #254 (line in Coconut source)
    "sumV",  #255 (line in Coconut source)
    "basis",  #256 (line in Coconut source)
    "basisFor",  #257 (line in Coconut source)
    "scaled",  #258 (line in Coconut source)
    "unit",  #259 (line in Coconut source)
    "outer", "_coconut_op_U5e_U2b_U5e", "_coconut_op_U5e_U2d_U5e", "_coconut_op_U2a_U5e", "_coconut_op_U5e_U2a", "_coconut_op_U5e_U2f"]  #260 (line in Coconut source)
