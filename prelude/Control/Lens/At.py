#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xee07b223

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Control/Lens/At.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.At: optics onto what's at a key or an index.

    {"a": 1} ^. at("b") == nothing
    {"a": 1} |> at("b") ?~ 2 == {"a": 1, "b": 2}
    [1, 2, 3] |> ix(1) .~ 20 == [1, 20, 3]
    {"a", "b"} |> contains("a") .~ False == {"b"}
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #11 (line in Coconut source)
from collections.abc import Set as _Set  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import rebuild  #13 (line in Coconut source)
from prelude.base.classes import _is_function  #13 (line in Coconut source)
from prelude.base.foldable import toList  #14 (line in Coconut source)
from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.instances import instance  #15 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #17 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #17 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import ilens  #18 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #19 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #20 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #20 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedLens  #20 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #20 (line in Coconut source)
from prelude.Data.Array import Array  #21 (line in Coconut source)
from prelude.Data.Array import update  #21 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #22 (line in Coconut source)
import prelude.Data.List.NonEmpty as NE  #23 (line in Coconut source)
from prelude.Data.Tree import Node  #24 (line in Coconut source)


class Ixed(T.Protocol):  #27 (line in Coconut source)
    """
    class Ixed m where
        ix :: Index m -> Traversal' m (IxValue m)
    -- __ix__(key, k) is ix(key)(k)(self)
    """  #32 (line in Coconut source)
    def __ix__(self, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #33 (line in Coconut source)
        ...  #33 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #33 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _set_index(s: T.Any, i: int, b: T.Any) -> T.Any:  #36 (line in Coconut source)
        """s with b at index i."""  #36 (line in Coconut source)

        _coconut_case_s_0 = s  #39 (line in Coconut source)
        _coconut_case_b_0 = b  #39 (line in Coconut source)
        if (hasattr)(_coconut_case_s_0, "_replace") and not (defines)(_coconut_case_s_0, "__traverse__"):  #43 (line in Coconut source)
            return _coconut_case_s_0._replace(**{_coconut_case_s_0._fields[i]: _coconut_case_b_0})  #44 (line in Coconut source)
        _coconut_case_s_1 = _coconut_sentinel  #45 (line in Coconut source)
        _coconut_where_xs_0 = list(toList(_coconut_case_s_1))  #46 (line in Coconut source)
        _coconut_where_n_0 = i % len(_coconut_where_xs_0)  #47 (line in Coconut source)


        return rebuild(_coconut_case_s_1, [*_coconut_where_xs_0[:_coconut_where_n_0], b, *_coconut_where_xs_0[_coconut_where_n_0 + 1:]])  #45 (line in Coconut source)

else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 s, i, b', {"s": 'T.Any', "i": 'int', "b": 'T.Any', "return": 'T.Any'})  #36 (line in Coconut source)
    def _set_index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
        """s with b at index i."""  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #39 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #39 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_1  #39 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_2  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                s = _coconut_match_set_name_s  #39 (line in Coconut source)
                i = _coconut_match_set_name_i  #39 (line in Coconut source)
                b = _coconut_match_set_name_b  #39 (line in Coconut source)
                if (hasattr)(s, "_replace") and not (defines)(s, "__traverse__"):  #43 (line in Coconut source)

                    return _coconut_tail_call_of(s._replace)(**{s._fields[i]: b})  #44 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #45 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #45 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #45 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #45 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_4  #45 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_5  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                s = _coconut_match_set_name_s  #45 (line in Coconut source)
                i = _coconut_match_set_name_i  #45 (line in Coconut source)
                b = _coconut_match_set_name_b  #45 (line in Coconut source)

                _coconut_where_xs_0 = list(toList(s))  #46 (line in Coconut source)
                _coconut_where_n_0 = i % len(_coconut_where_xs_0)  #47 (line in Coconut source)


                return _coconut_tail_call_of(rebuild)(s, [*_coconut_where_xs_0[:_coconut_where_n_0], b, *_coconut_where_xs_0[_coconut_where_n_0 + 1:]])  #45 (line in Coconut source)


        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_index', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def _ix_at(key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #50 (line in Coconut source)

        _coconut_case_key_0 = key  #52 (line in Coconut source)
        _coconut_case_s_2 = s  #52 (line in Coconut source)
        if (defines)(_coconut_case_s_2, "__ix__"):  #52 (line in Coconut source)
            return method(_coconut_case_s_2, "__ix__")(_coconut_case_key_0, k)  #52 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(s, _coconut_case_instance_0):  #54 (line in Coconut source)
            _coconut_case_s_3 = _coconut_sentinel  #53 (line in Coconut source)
            return ((fmap)(_coconut_partial(_with_key, _coconut_case_s_3, key), k(_coconut_case_s_3[key])) if key in _coconut_case_s_3 else pure(_coconut_case_s_3))  #54 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.is_instance(s, _coconut_case_instance_1):  #56 (line in Coconut source)
            _coconut_case_s_4 = _coconut_sentinel  #56 (line in Coconut source)
            return (fmap)(const(_coconut_case_s_4), k(())) if key in _coconut_case_s_4 else pure(_coconut_case_s_4)  #56 (line in Coconut source)
        _coconut_case_item_0 = s  #57 (line in Coconut source)
        if _coconut.bool():  #57 (line in Coconut source)
            _coconut_case_s_5 = _coconut_sentinel  #57 (line in Coconut source)
            return (fmap)(  #57 (line in Coconut source)
                lambda new: lambda x: new if x == key else _coconut_case_s_5(x),  #58 (line in Coconut source)
                k(_coconut_case_s_5(key)))  #57 (line in Coconut source)
        _coconut_case_s_6 = _coconut_sentinel  #60 (line in Coconut source)
        return (  #60 (line in Coconut source)
            (fmap)(_coconut_partial(_set_index, _coconut_case_s_6, key), k(_coconut_case_s_6[key])) if -len(_coconut_case_s_6) <= key < len(_coconut_case_s_6) else pure(_coconut_case_s_6))  #61 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('0 key, k, s', {"key": 'T.Any', "k": '_coconut.typing.Callable[[T.Any], T.Any]', "s": 'T.Any', "return": 'T.Any'})  #50 (line in Coconut source)
    def _ix_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #52 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #52 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #52 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_6  #52 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_7  #52 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                key = _coconut_match_set_name_key  #52 (line in Coconut source)
                k = _coconut_match_set_name_k  #52 (line in Coconut source)
                s = _coconut_match_set_name_s  #52 (line in Coconut source)
                if (defines)(s, "__ix__"):  #52 (line in Coconut source)

                    return _coconut_tail_call_of(method(s, "__ix__"))(key, k)  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_1 = False  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #53 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #53 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #53 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_9  #53 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_10  #53 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, _Mapping):  #53 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_11  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                key = _coconut_match_set_name_key  #53 (line in Coconut source)
                k = _coconut_match_set_name_k  #53 (line in Coconut source)
                s = _coconut_match_set_name_s  #53 (line in Coconut source)

                if key in s:  #54 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(_coconut_partial(_with_key, s, key), k(s[key]))  #54 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #54 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #56 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #56 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #56 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_12  #56 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_13  #56 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, _Set):  #56 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_14  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                key = _coconut_match_set_name_key  #56 (line in Coconut source)
                k = _coconut_match_set_name_k  #56 (line in Coconut source)
                s = _coconut_match_set_name_s  #56 (line in Coconut source)

                if key in s:  #56 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(const(s), k(()))  #56 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #57 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #57 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #57 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_15  #57 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_16  #57 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_17):  #57 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_17  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                key = _coconut_match_set_name_key  #57 (line in Coconut source)
                k = _coconut_match_set_name_k  #57 (line in Coconut source)
                s = _coconut_match_set_name_s  #57 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #57 (line in Coconut source)
                    lambda new: lambda x: new if x == key else s(x),  #58 (line in Coconut source)
                    k(s(key)))  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #60 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #60 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #60 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_18  #60 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_19  #60 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                key = _coconut_match_set_name_key  #60 (line in Coconut source)
                k = _coconut_match_set_name_k  #60 (line in Coconut source)
                s = _coconut_match_set_name_s  #60 (line in Coconut source)

                if -len(s) <= key < len(s):  #61 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(_coconut_partial(_set_index, s, key), k(s[key]))  #61 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #61 (line in Coconut source)



        if _coconut_match_check_1 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ix_at', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def _with_key(s: T.Any, key: T.Any, x: T.Any) -> T.Any:  #65 (line in Coconut source)
    return _coconut_tail_call_of(type(s))({**s, key: x})  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #65 (line in Coconut source)


def ix(key: T.Any) -> Traversal:  #68 (line in Coconut source)
    """
    ix :: Ixed m => Index m -> Traversal' m (IxValue m)
    -- a traversal onto the element at key (an index of a sequence, a key of
    --  a mapping, a path in a Tree, or an argument of a function), if
    --  there is one
    """  #74 (line in Coconut source)
    return _coconut_partial(plain, _coconut_partial(_ix_at, key))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ix)  #68 (line in Coconut source)


def iix(key: T.Any) -> IndexedTraversal:  #78 (line in Coconut source)
    """
    iix :: Ixed m => Index m -> IndexedTraversal' (Index m) m (IxValue m)
    """  #81 (line in Coconut source)
    return _coconut_lambda_partial(withIndices, lambda k, s: _ix_at(key, _coconut_partial(k, key), s))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iix)  #78 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _set_at(key: T.Any, s: T.Any, m: Maybe[T.Any]) -> T.Any:  #85 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_item_1 = s  #87 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        _coconut_case_item_2 = m  #87 (line in Coconut source)
        if _coconut.bool():  #87 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2)  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Just)  #87 (line in Coconut source)
            _coconut_case_s_7 = _coconut_case_item_1  #87 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_2))[0]  #87 (line in Coconut source)
            return _with_key(_coconut_case_s_7, key, x)  #87 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #88 (line in Coconut source)
        if _coconut.is_instance(s, _coconut_case_instance_3):  # type: ignore  #88 (line in Coconut source)
            _coconut_case_s_8 = s  # type: ignore  #88 (line in Coconut source)
            return type(_coconut_case_s_8)({k: v for k, v in _coconut_case_s_8.items() if k != key})  # type: ignore  #88 (line in Coconut source)
        if _coconut.isinstance(m, Just):  #89 (line in Coconut source)
            return s | {key}  #89 (line in Coconut source)
        return s - {key}  #90 (line in Coconut source)


else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('3 key, s, m', {"key": 'T.Any', "s": 'T.Any', "m": 'Maybe[T.Any]', "return": 'T.Any'})  #85 (line in Coconut source)
    def _set_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_sentinel  #85 (line in Coconut source)
        if not _coconut_match_check_2:  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #87 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[1], _Mapping)) and (_coconut.isinstance(_coconut_match_temp_22, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #87 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  #87 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_2 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #87 (line in Coconut source)
                        _coconut_match_check_2 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, Just, 'Just', 1, ())  #87 (line in Coconut source)
            if _coconut_match_check_2:  #87 (line in Coconut source)
                key = _coconut_match_set_name_key  #87 (line in Coconut source)
                s = _coconut_match_set_name_s  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)

                return _coconut_tail_call_of(_with_key)(s, key, x)  #87 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  # type: ignore  #88 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  # type: ignore  #88 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], _Mapping):  # type: ignore  #88 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  # type: ignore  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #88 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #88 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #88 (line in Coconut source)
                key = _coconut_match_set_name_key  # type: ignore  #88 (line in Coconut source)
                s = _coconut_match_set_name_s  # type: ignore  #88 (line in Coconut source)

                return _coconut_tail_call_of(type(s))({k: v for k, v in s.items() if k != key})  # type: ignore  #88 (line in Coconut source)

        if not _coconut_match_check_2:  #89 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #89 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #89 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_21 is _coconut_match_temp_23 or _coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #89 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_21 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_2 = True  #89 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #89 (line in Coconut source)
                        _coconut_match_check_2 = None  #89 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, Just, 'Just', 1, ())  #89 (line in Coconut source)
            if _coconut_match_check_2:  #89 (line in Coconut source)
                key = _coconut_match_set_name_key  #89 (line in Coconut source)
                s = _coconut_match_set_name_s  #89 (line in Coconut source)

                return s | {key}  #89 (line in Coconut source)

        if not _coconut_match_check_2:  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_2 = True  #90 (line in Coconut source)
            if _coconut_match_check_2:  #90 (line in Coconut source)
                key = _coconut_match_set_name_key  #90 (line in Coconut source)
                s = _coconut_match_set_name_s  #90 (line in Coconut source)

                return s - {key}  #90 (line in Coconut source)



        if not _coconut_match_check_2:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_at', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #85 (line in Coconut source)




@_coconut_tco  #93 (line in Coconut source)
def _get_at(key: T.Any, s: T.Any) -> Maybe[T.Any]:  #93 (line in Coconut source)
    if key not in s:  #94 (line in Coconut source)
        return nothing  #94 (line in Coconut source)
    return _coconut_tail_call_of(Just)(s[key] if (isinstance)(s, _Mapping) else ())  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_at)  #93 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def at(key: T.Any) -> Lens:  #97 (line in Coconut source)
    """
    at :: At m => Index m -> Lens' m (Maybe (IxValue m))
    -- a lens onto the value at key in a mapping, as a Maybe (or onto
    --  whether key is in a set, as a Maybe of ()); setting it to Nothing
    --  removes the key
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(_get_at, key), _coconut_partial(_set_at, key))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #97 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def iat(key: T.Any) -> IndexedLens:  #107 (line in Coconut source)
    """
    iat :: At m => Index m -> IndexedLens' (Index m) m (Maybe (IxValue m))
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(ilens)(lambda s: (key, _get_at(key, s)), _coconut_partial(_set_at, key))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iat)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def sans(key: T.Any, s: T.Any) -> T.Any:  #114 (line in Coconut source)
    """
    sans :: At m => Index m -> m -> m
    -- a mapping or a set without a key
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(set)(at(key), nothing, s)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sans)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def contains(key: T.Any) -> Lens:  #122 (line in Coconut source)
    """
    contains :: Contains m => Index m -> Lens' m Bool
    -- whether key is in a set
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda s: key in s, lambda s, there: _set_at(key, s, Just(()) if there else nothing))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def icontains(key: T.Any) -> IndexedLens:  #130 (line in Coconut source)
    """
    icontains :: Contains m => Index m -> IndexedLens' (Index m) m Bool
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(ilens)(  #134 (line in Coconut source)
        lambda s: (key, key in s),  #135 (line in Coconut source)
        lambda s, there: _set_at(key, s, Just(()) if there else nothing))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(icontains)  #130 (line in Coconut source)


@instance(Array)  #140 (line in Coconut source)
class _ArrayIxed():  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #142 (line in Coconut source)
        _coconut_where_m_0 = self.__atMaybe__(key)  #147 (line in Coconut source)


        if (isinstance)(_coconut_where_m_0, Just):  #144 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda x: update(self, [(key, x),]), k(_coconut_where_m_0.x))  #143 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #145 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #147 (line in Coconut source)

@instance(NonEmpty)  #150 (line in Coconut source)
class _NonEmptyIxed():  #151 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #152 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NE.fromList, _ix_at(key, k, NE.toList(self)))  #153 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #153 (line in Coconut source)

@instance(Node)  #156 (line in Coconut source)
class _TreeIxed():  #157 (line in Coconut source)
    if TYPE_CHECKING:  #158 (line in Coconut source)
        @_coconut_tco  #158 (line in Coconut source)
        def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #158 (line in Coconut source)

            _coconut_case_self_0 = self  #160 (line in Coconut source)
            _coconut_case_key_1 = key  #160 (line in Coconut source)
            if not _coconut_case_key_1:  #160 (line in Coconut source)
                return (fmap)(  #160 (line in Coconut source)
                    lambda x: Node(x, _coconut_case_self_0.subForest),  #161 (line in Coconut source)
                    k(_coconut_case_self_0.rootLabel))  #160 (line in Coconut source)
            return (fmap)(  #167 (line in Coconut source)
                lambda ts: Node(self.rootLabel, ts),  #168 (line in Coconut source)
                _ix_at(key[0], lambda st: _ix_at(key[1:], k, st), self.subForest))  #167 (line in Coconut source)


    else:  #158 (line in Coconut source)
        @_coconut_tco  #158 (line in Coconut source)
        @_coconut_match_params('0 self, key, k', {"self": 'T.Any', "key": 'T.Any', "k": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #158 (line in Coconut source)
        def __ix__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #158 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #158 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #158 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
            if not _coconut_match_check_3:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #160 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #160 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #160 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_25  #160 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_26  #160 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_27  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_3 = True  #160 (line in Coconut source)
                if _coconut_match_check_3:  #160 (line in Coconut source)
                    self = _coconut_match_set_name_self  #160 (line in Coconut source)
                    key = _coconut_match_set_name_key  #160 (line in Coconut source)
                    k = _coconut_match_set_name_k  #160 (line in Coconut source)
                    if not key:  #160 (line in Coconut source)

                        return _coconut_tail_call_of((fmap))(  #160 (line in Coconut source)
                            lambda x: Node(x, self.subForest),  #161 (line in Coconut source)
                            k(self.rootLabel))  #160 (line in Coconut source)
                    else:  #160 (line in Coconut source)
                        _coconut_match_check_3 = False  #160 (line in Coconut source)

            if not _coconut_match_check_3:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #163 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #163 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #163 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_28  #163 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_29  #163 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_30  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_3 = True  #163 (line in Coconut source)
                if _coconut_match_check_3:  #163 (line in Coconut source)
                    self = _coconut_match_set_name_self  #163 (line in Coconut source)
                    key = _coconut_match_set_name_key  #163 (line in Coconut source)
                    k = _coconut_match_set_name_k  #163 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #167 (line in Coconut source)
                        lambda ts: Node(self.rootLabel, ts),  #168 (line in Coconut source)
                        _ix_at(key[0], lambda st: _ix_at(key[1:], k, st), self.subForest))  #167 (line in Coconut source)



            if _coconut_match_check_3 is False:  #158 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ix__', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #163 (line in Coconut source)

__all__ = [  #172 (line in Coconut source)
    "Ixed",  #173 (line in Coconut source)
    "ix",  #174 (line in Coconut source)
    "iix",  #175 (line in Coconut source)
    "at",  #176 (line in Coconut source)
    "iat",  #177 (line in Coconut source)
    "sans",  #178 (line in Coconut source)
    "contains",  #179 (line in Coconut source)
    "icontains"]  #180 (line in Coconut source)
