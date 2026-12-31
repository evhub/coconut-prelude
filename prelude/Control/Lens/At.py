#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b72b8aa

# Compiled with Coconut version 3.4.0-post_dev116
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
    _coconut_header_info = ('3.4.0-post_dev116', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        if (hasattr)(_coconut_case_s_0, "_replace") and not (defines)(_coconut_case_s_0, "__traverse__"):  #42 (line in Coconut source)
            return _coconut_case_s_0._replace(**{_coconut_case_s_0._fields[i]: _coconut_case_b_0})  #43 (line in Coconut source)
        _coconut_case_s_1 = _coconut_sentinel  #44 (line in Coconut source)
        _coconut_where_xs_0 = list(toList(_coconut_case_s_1))  #45 (line in Coconut source)
        _coconut_where_n_0 = i % len(_coconut_where_xs_0)  #46 (line in Coconut source)


        return rebuild(_coconut_case_s_1, [*_coconut_where_xs_0[:_coconut_where_n_0], b, *_coconut_where_xs_0[_coconut_where_n_0 + 1:]])  #44 (line in Coconut source)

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
                if (hasattr)(s, "_replace") and not (defines)(s, "__traverse__"):  #42 (line in Coconut source)

                    return _coconut_tail_call_of(s._replace)(**{s._fields[i]: b})  #43 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #44 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #44 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #44 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #44 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_4  #44 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_5  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                s = _coconut_match_set_name_s  #44 (line in Coconut source)
                i = _coconut_match_set_name_i  #44 (line in Coconut source)
                b = _coconut_match_set_name_b  #44 (line in Coconut source)

                _coconut_where_xs_0 = list(toList(s))  #45 (line in Coconut source)
                _coconut_where_n_0 = i % len(_coconut_where_xs_0)  #46 (line in Coconut source)


                return _coconut_tail_call_of(rebuild)(s, [*_coconut_where_xs_0[:_coconut_where_n_0], b, *_coconut_where_xs_0[_coconut_where_n_0 + 1:]])  #44 (line in Coconut source)


        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_index', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def _ix_at(key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #49 (line in Coconut source)

        _coconut_case_key_0 = key  #51 (line in Coconut source)
        _coconut_case_s_2 = s  #51 (line in Coconut source)
        if (defines)(_coconut_case_s_2, "__ix__"):  #51 (line in Coconut source)
            return method(_coconut_case_s_2, "__ix__")(_coconut_case_key_0, k)  #51 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #52 (line in Coconut source)
        if _coconut.is_instance(s, _coconut_case_instance_0):  #53 (line in Coconut source)
            _coconut_case_s_3 = _coconut_sentinel  #52 (line in Coconut source)
            return ((fmap)(_coconut_partial(_with_key, _coconut_case_s_3, key), k(_coconut_case_s_3[key])) if key in _coconut_case_s_3 else pure(_coconut_case_s_3))  #53 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.is_instance(s, _coconut_case_instance_1):  #55 (line in Coconut source)
            _coconut_case_s_4 = _coconut_sentinel  #55 (line in Coconut source)
            return (fmap)(const(_coconut_case_s_4), k(())) if key in _coconut_case_s_4 else pure(_coconut_case_s_4)  #55 (line in Coconut source)
        _coconut_case_item_0 = s  #56 (line in Coconut source)
        if _coconut.bool():  #56 (line in Coconut source)
            _coconut_case_s_5 = _coconut_sentinel  #56 (line in Coconut source)
            return (fmap)(  #56 (line in Coconut source)
                lambda new: lambda x: new if x == key else _coconut_case_s_5(x),  #57 (line in Coconut source)
                k(_coconut_case_s_5(key)))  #56 (line in Coconut source)
        _coconut_case_s_6 = _coconut_sentinel  #59 (line in Coconut source)
        return (  #59 (line in Coconut source)
            (fmap)(_coconut_partial(_set_index, _coconut_case_s_6, key), k(_coconut_case_s_6[key])) if -len(_coconut_case_s_6) <= key < len(_coconut_case_s_6) else pure(_coconut_case_s_6))  #60 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('0 key, k, s', {"key": 'T.Any', "k": '_coconut.typing.Callable[[T.Any], T.Any]', "s": 'T.Any', "return": 'T.Any'})  #49 (line in Coconut source)
    def _ix_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #51 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #51 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #51 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_6  #51 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_7  #51 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                key = _coconut_match_set_name_key  #51 (line in Coconut source)
                k = _coconut_match_set_name_k  #51 (line in Coconut source)
                s = _coconut_match_set_name_s  #51 (line in Coconut source)
                if (defines)(s, "__ix__"):  #51 (line in Coconut source)

                    return _coconut_tail_call_of(method(s, "__ix__"))(key, k)  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_1 = False  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #52 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #52 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #52 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_9  #52 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_10  #52 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, _Mapping):  #52 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_11  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                key = _coconut_match_set_name_key  #52 (line in Coconut source)
                k = _coconut_match_set_name_k  #52 (line in Coconut source)
                s = _coconut_match_set_name_s  #52 (line in Coconut source)

                if key in s:  #53 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(_coconut_partial(_with_key, s, key), k(s[key]))  #53 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #53 (line in Coconut source)

        if not _coconut_match_check_1:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #55 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #55 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #55 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_12  #55 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_13  #55 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, _Set):  #55 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_14  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_1 = True  #55 (line in Coconut source)
            if _coconut_match_check_1:  #55 (line in Coconut source)
                key = _coconut_match_set_name_key  #55 (line in Coconut source)
                k = _coconut_match_set_name_k  #55 (line in Coconut source)
                s = _coconut_match_set_name_s  #55 (line in Coconut source)

                if key in s:  #55 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(const(s), k(()))  #55 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #56 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #56 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #56 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_15  #56 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_16  #56 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_17):  #56 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_17  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                key = _coconut_match_set_name_key  #56 (line in Coconut source)
                k = _coconut_match_set_name_k  #56 (line in Coconut source)
                s = _coconut_match_set_name_s  #56 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #56 (line in Coconut source)
                    lambda new: lambda x: new if x == key else s(x),  #57 (line in Coconut source)
                    k(s(key)))  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #59 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #59 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #59 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_18  #59 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_19  #59 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                key = _coconut_match_set_name_key  #59 (line in Coconut source)
                k = _coconut_match_set_name_k  #59 (line in Coconut source)
                s = _coconut_match_set_name_s  #59 (line in Coconut source)

                if -len(s) <= key < len(s):  #60 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(_coconut_partial(_set_index, s, key), k(s[key]))  #60 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #60 (line in Coconut source)



        if _coconut_match_check_1 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ix_at', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




@_coconut_tco  #64 (line in Coconut source)
def _with_key(s: T.Any, key: T.Any, x: T.Any) -> T.Any:  #64 (line in Coconut source)
    return _coconut_tail_call_of(type(s))({**s, key: x})  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #64 (line in Coconut source)


def ix(key: T.Any) -> Traversal:  #67 (line in Coconut source)
    """
    ix :: Ixed m => Index m -> Traversal' m (IxValue m)
    -- a traversal onto the element at key (an index of a sequence, a key of
    --  a mapping, a path in a Tree, or an argument of a function), if
    --  there is one
    """  #73 (line in Coconut source)
    return _coconut_partial(plain, _coconut_partial(_ix_at, key))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ix)  #67 (line in Coconut source)


def iix(key: T.Any) -> IndexedTraversal:  #77 (line in Coconut source)
    """
    iix :: Ixed m => Index m -> IndexedTraversal' (Index m) m (IxValue m)
    """  #80 (line in Coconut source)
    return _coconut_lambda_partial(withIndices, lambda k, s: _ix_at(key, _coconut_partial(k, key), s))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iix)  #77 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def _set_at(key: T.Any, s: T.Any, m: Maybe[T.Any]) -> T.Any:  #84 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_item_1 = s  #86 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        _coconut_case_item_2 = m  #86 (line in Coconut source)
        if _coconut.bool():  #86 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2)  #86 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Just)  #86 (line in Coconut source)
            _coconut_case_s_7 = _coconut_case_item_1  #86 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_2))[0]  #86 (line in Coconut source)
            return _with_key(_coconut_case_s_7, key, x)  #86 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        if _coconut.is_instance(s, _coconut_case_instance_3):  # type: ignore  #87 (line in Coconut source)
            _coconut_case_s_8 = s  # type: ignore  #87 (line in Coconut source)
            return type(_coconut_case_s_8)({k: v for k, v in _coconut_case_s_8.items() if k != key})  # type: ignore  #87 (line in Coconut source)
        if _coconut.isinstance(m, Just):  #88 (line in Coconut source)
            return s | {key}  #88 (line in Coconut source)
        return s - {key}  #89 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('3 key, s, m', {"key": 'T.Any', "s": 'T.Any', "m": 'Maybe[T.Any]', "return": 'T.Any'})  #84 (line in Coconut source)
    def _set_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        if not _coconut_match_check_2:  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #86 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[1], _Mapping)) and (_coconut.isinstance(_coconut_match_temp_21, Just)):  #86 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  #86 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_2 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #86 (line in Coconut source)
                        _coconut_match_check_2 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, Just, 'Just', 1, ())  #86 (line in Coconut source)
            if _coconut_match_check_2:  #86 (line in Coconut source)
                key = _coconut_match_set_name_key  #86 (line in Coconut source)
                s = _coconut_match_set_name_s  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)

                return _coconut_tail_call_of(_with_key)(s, key, x)  #86 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  # type: ignore  #87 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  # type: ignore  #87 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], _Mapping):  # type: ignore  #87 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  # type: ignore  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #87 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #87 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #87 (line in Coconut source)
                key = _coconut_match_set_name_key  # type: ignore  #87 (line in Coconut source)
                s = _coconut_match_set_name_s  # type: ignore  #87 (line in Coconut source)

                return _coconut_tail_call_of(type(s))({k: v for k, v in s.items() if k != key})  # type: ignore  #87 (line in Coconut source)

        if not _coconut_match_check_2:  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #88 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #88 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_2 = True  #88 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #88 (line in Coconut source)
                        _coconut_match_check_2 = None  #88 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, Just, 'Just', 1, ())  #88 (line in Coconut source)
            if _coconut_match_check_2:  #88 (line in Coconut source)
                key = _coconut_match_set_name_key  #88 (line in Coconut source)
                s = _coconut_match_set_name_s  #88 (line in Coconut source)

                return s | {key}  #88 (line in Coconut source)

        if not _coconut_match_check_2:  #89 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_2 = True  #89 (line in Coconut source)
            if _coconut_match_check_2:  #89 (line in Coconut source)
                key = _coconut_match_set_name_key  #89 (line in Coconut source)
                s = _coconut_match_set_name_s  #89 (line in Coconut source)

                return s - {key}  #89 (line in Coconut source)



        if not _coconut_match_check_2:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_at', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #84 (line in Coconut source)




@_coconut_tco  #92 (line in Coconut source)
def _get_at(key: T.Any, s: T.Any) -> Maybe[T.Any]:  #92 (line in Coconut source)
    if key not in s:  #93 (line in Coconut source)
        return nothing  #93 (line in Coconut source)
    return _coconut_tail_call_of(Just)(s[key] if (isinstance)(s, _Mapping) else ())  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_at)  #92 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def at(key: T.Any) -> Lens:  #96 (line in Coconut source)
    """
    at :: At m => Index m -> Lens' m (Maybe (IxValue m))
    -- a lens onto the value at key in a mapping, as a Maybe (or onto
    --  whether key is in a set, as a Maybe of ()); setting it to Nothing
    --  removes the key
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(_get_at, key), _coconut_partial(_set_at, key))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #96 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def iat(key: T.Any) -> IndexedLens:  #106 (line in Coconut source)
    """
    iat :: At m => Index m -> IndexedLens' (Index m) m (Maybe (IxValue m))
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(ilens)(lambda s: (key, _get_at(key, s)), _coconut_partial(_set_at, key))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iat)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def sans(key: T.Any, s: T.Any) -> T.Any:  #113 (line in Coconut source)
    """
    sans :: At m => Index m -> m -> m
    -- a mapping or a set without a key
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(set)(at(key), nothing, s)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sans)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def contains(key: T.Any) -> Lens:  #121 (line in Coconut source)
    """
    contains :: Contains m => Index m -> Lens' m Bool
    -- whether key is in a set
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda s: key in s, lambda s, there: _set_at(key, s, Just(()) if there else nothing))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def icontains(key: T.Any) -> IndexedLens:  #129 (line in Coconut source)
    """
    icontains :: Contains m => Index m -> IndexedLens' (Index m) m Bool
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(ilens)(  #133 (line in Coconut source)
        lambda s: (key, key in s),  #134 (line in Coconut source)
        lambda s, there: _set_at(key, s, Just(()) if there else nothing))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(icontains)  #129 (line in Coconut source)


@instance(Array)  #139 (line in Coconut source)
class _ArrayIxed():  #140 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #141 (line in Coconut source)
        _coconut_where_m_0 = self.__atMaybe__(key)  #146 (line in Coconut source)


        if (isinstance)(_coconut_where_m_0, Just):  #143 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda x: update(self, [(key, x),]), k(_coconut_where_m_0.x))  #142 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #144 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #146 (line in Coconut source)

@instance(NonEmpty)  #149 (line in Coconut source)
class _NonEmptyIxed():  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #151 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NE.fromList, _ix_at(key, k, NE.toList(self)))  #152 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #152 (line in Coconut source)

@instance(Node)  #155 (line in Coconut source)
class _TreeIxed():  #156 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        @_coconut_tco  #157 (line in Coconut source)
        def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #157 (line in Coconut source)

            _coconut_case_self_0 = self  #159 (line in Coconut source)
            _coconut_case_key_1 = key  #159 (line in Coconut source)
            if not _coconut_case_key_1:  #159 (line in Coconut source)
                return (fmap)(  #159 (line in Coconut source)
                    lambda x: Node(x, _coconut_case_self_0.subForest),  #160 (line in Coconut source)
                    k(_coconut_case_self_0.rootLabel))  #159 (line in Coconut source)
            return (fmap)(  #166 (line in Coconut source)
                lambda ts: Node(self.rootLabel, ts),  #167 (line in Coconut source)
                _ix_at(key[0], lambda st: _ix_at(key[1:], k, st), self.subForest))  #166 (line in Coconut source)


    else:  #157 (line in Coconut source)
        @_coconut_tco  #157 (line in Coconut source)
        @_coconut_match_params('0 self, key, k', {"self": 'T.Any', "key": 'T.Any', "k": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #157 (line in Coconut source)
        def __ix__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #157 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #157 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #157 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
            if not _coconut_match_check_3:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #159 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #159 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #159 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_25  #159 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_26  #159 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_27  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_3 = True  #159 (line in Coconut source)
                if _coconut_match_check_3:  #159 (line in Coconut source)
                    self = _coconut_match_set_name_self  #159 (line in Coconut source)
                    key = _coconut_match_set_name_key  #159 (line in Coconut source)
                    k = _coconut_match_set_name_k  #159 (line in Coconut source)
                    if not key:  #159 (line in Coconut source)

                        return _coconut_tail_call_of((fmap))(  #159 (line in Coconut source)
                            lambda x: Node(x, self.subForest),  #160 (line in Coconut source)
                            k(self.rootLabel))  #159 (line in Coconut source)
                    else:  #159 (line in Coconut source)
                        _coconut_match_check_3 = False  #159 (line in Coconut source)

            if not _coconut_match_check_3:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #162 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #162 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #162 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_28  #162 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_29  #162 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_30  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_3 = True  #162 (line in Coconut source)
                if _coconut_match_check_3:  #162 (line in Coconut source)
                    self = _coconut_match_set_name_self  #162 (line in Coconut source)
                    key = _coconut_match_set_name_key  #162 (line in Coconut source)
                    k = _coconut_match_set_name_k  #162 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #166 (line in Coconut source)
                        lambda ts: Node(self.rootLabel, ts),  #167 (line in Coconut source)
                        _ix_at(key[0], lambda st: _ix_at(key[1:], k, st), self.subForest))  #166 (line in Coconut source)



            if _coconut_match_check_3 is False:  #157 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ix__', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #162 (line in Coconut source)

__all__ = [  #171 (line in Coconut source)
    "Ixed",  #172 (line in Coconut source)
    "ix",  #173 (line in Coconut source)
    "iix",  #174 (line in Coconut source)
    "at",  #175 (line in Coconut source)
    "iat",  #176 (line in Coconut source)
    "sans",  #177 (line in Coconut source)
    "contains",  #178 (line in Coconut source)
    "icontains"]  #179 (line in Coconut source)
