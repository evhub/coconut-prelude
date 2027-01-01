#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf21ffe1c

# Compiled with Coconut version 3.4.0-post_dev137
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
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

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #35 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_xs_0 = xs  #34 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__crosswalk__"):  #34 (line in Coconut source)
            return method(_coconut_case_xs_0, "__crosswalk__")(func)  #34 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #35 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #35 (line in Coconut source)
            return nil  #35 (line in Coconut source)
        if _coconut.isinstance(xs, Just):  #36 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #36 (line in Coconut source)
            return fmap(Just, func(_coconut_case_x_0))  #36 (line in Coconut source)
        if _coconut.isinstance(xs, This):  #37 (line in Coconut source)
            return nil  #37 (line in Coconut source)
        if _coconut.isinstance(xs, That):  #38 (line in Coconut source)
            _coconut_case_y_0 = _coconut_sentinel  #38 (line in Coconut source)
            return fmap(That, func(_coconut_case_y_0))  #38 (line in Coconut source)
        if _coconut.isinstance(xs, These):  #39 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_y_1 = _coconut_sentinel  #39 (line in Coconut source)
            return fmap(_coconut_partial(These, _coconut_case_x_1), func(_coconut_case_y_1))  #39 (line in Coconut source)
        if _coconut.isinstance(xs, Identity):  #40 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #40 (line in Coconut source)
            return fmap(Identity, func(_coconut_case_x_2))  #40 (line in Coconut source)
        # foldr (alignWith cons . func) nil, with each list rebuilt like xs (so
        #  strs stay strs, and other iterables become lists)
        _coconut_case_xs_1 = _coconut_sentinel  #43 (line in Coconut source)
        example = _coconut_case_xs_1 if (isinstance)(_coconut_case_xs_1, _Sequence) else []  #44 (line in Coconut source)
        return fmap(  #45 (line in Coconut source)
            _coconut_partial(rebuild, example), foldr(lambda x, acc: alignWith(_cons, func(x), acc), nil, _coconut_case_xs_1))  #46 (line in Coconut source)


else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "xs": 'T.Any', "return": 'T.Any'})  #29 (line in Coconut source)
    def crosswalk(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """
    crosswalk :: (Crosswalk t, Align f) => (a -> f b) -> t a -> f (t b)
    """  #29 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #34 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #34 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                func = _coconut_match_set_name_func  #34 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #34 (line in Coconut source)
                if (defines)(xs, "__crosswalk__"):  #34 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__crosswalk__"))(func)  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2:  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #35 (line in Coconut source)
                        _coconut_match_check_0 = None  #35 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)

                return nil  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #36 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #36 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #36 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #36 (line in Coconut source)
                        _coconut_match_check_0 = None  #36 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                func = _coconut_match_set_name_func  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(Just, func(x))  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2:  #37 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #37 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, This, 'This', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #37 (line in Coconut source)
                        _coconut_match_check_0 = None  #37 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, This, 'This', 1, ())  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)

                return nil  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #38 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, That, 'That', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #38 (line in Coconut source)
                        _coconut_match_check_0 = None  #38 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, That, 'That', 1, ())  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                func = _coconut_match_set_name_func  #38 (line in Coconut source)
                y = _coconut_match_set_name_y  #38 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(That, func(y))  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #39 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, These, 'These', 2)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #39 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_11[1]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #39 (line in Coconut source)
                        _coconut_match_check_0 = None  #39 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, These, 'These', 2, ())  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                func = _coconut_match_set_name_func  #39 (line in Coconut source)
                x = _coconut_match_set_name_x  #39 (line in Coconut source)
                y = _coconut_match_set_name_y  #39 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(These, x), func(y))  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity)):  #40 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #40 (line in Coconut source)
                        _coconut_match_check_0 = None  #40 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Identity, 'Identity', 1, ())  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                func = _coconut_match_set_name_func  #40 (line in Coconut source)
                x = _coconut_match_set_name_x  #40 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(Identity, func(x))  #40 (line in Coconut source)



        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #43 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #43 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #43 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_15  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                func = _coconut_match_set_name_func  #43 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #43 (line in Coconut source)

                example = xs if (isinstance)(xs, _Sequence) else []  #44 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(_coconut_partial(  #45 (line in Coconut source)
                    rebuild, example), foldr(lambda x, acc: alignWith(_cons, func(x), acc), nil, xs))  #46 (line in Coconut source)



        if not _coconut_match_check_0:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def crosswalk', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #29 (line in Coconut source)




@_coconut_tco  #50 (line in Coconut source)
def sequenceL(xs: T.Any) -> T.Any:  #50 (line in Coconut source)
    """
    sequenceL :: (Crosswalk t, Align f) => t (f a) -> f (t a)
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(crosswalk)(ident, xs)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceL)  #50 (line in Coconut source)


__all__ = [  #57 (line in Coconut source)
    "crosswalk",  #58 (line in Coconut source)
    "sequenceL"]  #59 (line in Coconut source)
