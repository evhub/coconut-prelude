#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9607f2de

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Prometheus/Metric/Vector.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prometheus.Metric.Vector (from the prometheus-client package): a metric for
each label.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import asIO  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.Control.Monad import mapM  #13 (line in Coconut source)
from prelude.Data.IORef import IORef  #14 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #14 (line in Coconut source)
from prelude.Data.IORef import newIORef  #14 (line in Coconut source)
from prelude.Data.IORef import readIORef  #14 (line in Coconut source)
from prelude.Data.Map import delete  #15 (line in Coconut source)
from prelude.Prometheus.Label import labelPairs  #16 (line in Coconut source)
from prelude.Prometheus.Metric import Metric  #17 (line in Coconut source)
from prelude.Prometheus.Metric import Sample  #17 (line in Coconut source)
from prelude.Prometheus.Metric import SampleGroup  #17 (line in Coconut source)
from prelude.Prometheus.MonadMonitor import doIO  #18 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    _Made = _coconut.TypeAliasType("_Made", '(_coconut.typing.Tuple[_coconut_typevar_M_0, IO[_coconut.typing.Sequence[SampleGroup]]])', type_params=(_coconut_typevar_M_0,))  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _Made = _coconut_type_alias('_Made', '(_coconut.typing.Tuple[_coconut_typevar_M_0, IO[_coconut.typing.Sequence[SampleGroup]]])', _coconut.globals(), None, None, (_coconut_typevar_M_0,))  #21 (line in Coconut source)



_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_Vector(_coconut.typing.Tuple['_coconut_typevar_L_0', 'Metric[_coconut_typevar_M_1]', 'IORef[frozendict[_coconut_typevar_L_0, _Made[_coconut_typevar_M_1]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_M_1]):  #24 (line in Coconut source)
        __match_args__ = ('vectorKeys', 'vectorMetric', 'vectorState')  #24 (line in Coconut source)
        def __new__(cls,  #24 (line in Coconut source)
            vectorKeys: '_coconut_typevar_L_0',  #25 (line in Coconut source)
            vectorMetric: 'Metric[_coconut_typevar_M_1]',  #26 (line in Coconut source)
            vectorState: 'IORef[frozendict[_coconut_typevar_L_0, _Made[_coconut_typevar_M_1]]]'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def vectorKeys(self) -> '_coconut_typevar_L_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def vectorMetric(self) -> 'Metric[_coconut_typevar_M_1]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def vectorState(self) -> 'IORef[frozendict[_coconut_typevar_L_0, _Made[_coconut_typevar_M_1]]]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_Vector(_coconut.NamedTuple("Vector", [("vectorKeys", '_coconut_typevar_L_0'), ("vectorMetric", 'Metric[_coconut_typevar_M_1]'), ("vectorState", 'IORef[frozendict[_coconut_typevar_L_0, _Made[_coconut_typevar_M_1]]]')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_M_1]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class Vector(_coconut_data_fields_Vector[_coconut_typevar_L_0, _coconut_typevar_M_1], _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_M_1]):  #24 (line in Coconut source)
    """
    data Vector l m
    """  #31 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('vectorKeys', 'vectorMetric', 'vectorState')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        vectorKeys: _coconut_typevar_L_0  #24 (line in Coconut source)
        vectorMetric: Metric[_coconut_typevar_M_1]  #24 (line in Coconut source)
        vectorState: IORef[frozendict[_coconut_typevar_L_0, _Made[_coconut_typevar_M_1]]]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vectorKeys, vectorMetric, vectorState,) = _coconut.data_field_getters(3)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __show__(self) -> str:  #33 (line in Coconut source)
        return "<Vector>"  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vectorKeys', 'vectorMetric', 'vectorState'))  #33 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _checked_key(key: str) -> str:  #36 (line in Coconut source)
        """Raises an error if a label can't have this name."""  #36 (line in Coconut source)

        if (key == "instance" or key == "job" or key == "quantile"):  #39 (line in Coconut source)
            _coconut_case_key_0 = key  #39 (line in Coconut source)
            return error(f"The label '{_coconut_case_key_0}' is reserved.")  #40 (line in Coconut source)
        if key == "":  #41 (line in Coconut source)
            return error("Empty labels are not allowed.")  #42 (line in Coconut source)
        if _re.fullmatch("[a-zA-Z_][a-zA-Z0-9_]*", key) is None:  #43 (line in Coconut source)
            return error(f"The label '{key}' is not valid.")  #44 (line in Coconut source)
        return key  #45 (line in Coconut source)


else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 key', {"key": 'str', "return": 'str'})  #36 (line in Coconut source)
    def _checked_key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
        """Raises an error if a label can't have this name."""  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #39 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_0  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_check_0 = False  #39 (line in Coconut source)
                if not _coconut_match_check_0:  #39 (line in Coconut source)
                    if _coconut_match_temp_0 == "instance":  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)

                if not _coconut_match_check_0:  #39 (line in Coconut source)
                    if _coconut_match_temp_0 == "job":  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)

                if not _coconut_match_check_0:  #39 (line in Coconut source)
                    if _coconut_match_temp_0 == "quantile":  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)

            if _coconut_match_check_0:  #39 (line in Coconut source)
                key = _coconut_match_set_name_key  #39 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"The label '{key}' is reserved.")  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                if _coconut_match_args[0] == "":  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)

                return _coconut_tail_call_of(error)("Empty labels are not allowed.")  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #43 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_1  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                key = _coconut_match_set_name_key  #43 (line in Coconut source)
                if _re.fullmatch("[a-zA-Z_][a-zA-Z0-9_]*", key) is None:  #43 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"The label '{key}' is not valid.")  #44 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut_match_check_0 = False  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #45 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_2  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                key = _coconut_match_set_name_key  #45 (line in Coconut source)

                return key  #45 (line in Coconut source)



        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checked_key', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




def _by_label(metrics: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]:  #48 (line in Coconut source)
    return sorted(metrics.items(), key=_coconut.operator.itemgetter((0)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_label)  #48 (line in Coconut source)


def _with_labels(keys: T.Any, label: T.Any, group: SampleGroup) -> _coconut.typing.Sequence[Sample]:  #51 (line in Coconut source)
    return [s._replace(sampleLabels=[*labelPairs(keys, label), *s.sampleLabels])  #52 (line in Coconut source)
        for s in group.samples]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_labels)  #51 (line in Coconut source)


@do  #57 (line in Coconut source)
@_coconut_lazy_annotated  #58 (line in Coconut source)
async def _collected(keys: T.Any, ref: IORef[T.Any]) -> IO[_coconut.typing.Sequence[SampleGroup]]:  #58 (line in Coconut source)
    metrics = _by_label(await readIORef(ref))  #59 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda groups: (label, groups), collect)) for [label, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, collect] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #61 (line in Coconut source)
    else:  #60 (line in Coconut source)
        @_coconut_tco  #60 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #60 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_set_name_label = _coconut.unmatched  #60 (line in Coconut source)
                _coconut_match_set_name_collect = _coconut.unmatched  #60 (line in Coconut source)
                label = _coconut.unmatched  #61 (line in Coconut source)
                collect = _coconut.unmatched  #61 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, (_, collect)))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #60 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, (_, collect)))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_set_name_label = _coconut_match_temp_3[0]  #60 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[1]  #60 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, (_, collect)))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_set_name_collect = _coconut_match_temp_4[1]  #60 (line in Coconut source)
            if _coconut_match_kwargs:  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, (_, collect)))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            label = _coconut_match_set_name_label  #60 (line in Coconut source)
            collect = _coconut_match_set_name_collect  #60 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #60 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, (_, collect)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda groups: (label, groups), collect)  #61 (line in Coconut source)

    collected = await mapM(  #60 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(fmap(lambda groups: (label, groups), collect)) for [label, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, collect] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #61 (line in Coconut source)
        metrics)  #62 (line in Coconut source)
    groups = [(label, group) for label, gs in collected for group in gs]  #64 (line in Coconut source)
    return pure([  #65 (line in Coconut source)
        SampleGroup(groups[0][1].sampleInfo, groups[0][1].sampleType, [  #66 (line in Coconut source)
            *flatten((_with_labels(keys, label, group) for label, group in groups)),]),  #67 (line in Coconut source)
        ] if groups else [])  #69 (line in Coconut source)



if not TYPE_CHECKING:  #72 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #72 (line in Coconut source)
if TYPE_CHECKING:  #72 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: str, metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[str, _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: (_coconut.typing.Tuple[str, str]), metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[(_coconut.typing.Tuple[str, str]), _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: (_coconut.typing.Tuple[str, str, str]), metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[(_coconut.typing.Tuple[str, str, str]), _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: (_coconut.typing.Tuple[str, str, str, str]), metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[(_coconut.typing.Tuple[str, str, str, str]), _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: (_coconut.typing.Tuple[str, str, str, str, str]), metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[(_coconut.typing.Tuple[str, str, str, str, str]), _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: (_coconut.typing.Tuple[str, str, str, str, str, str]), metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[(_coconut.typing.Tuple[str, str, str, str, str, str]), _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: (_coconut.typing.Tuple[str, str, str, str, str, str, str]), metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[(_coconut.typing.Tuple[str, str, str, str, str, str, str]), _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: (_coconut.typing.Tuple[str, str, str, str, str, str, str, str]), metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[(_coconut.typing.Tuple[str, str, str, str, str, str, str, str]), _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut.typing.overload  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(labels: (_coconut.typing.Tuple[str, str, str, str, str, str, str, str, str]), metric: Metric[_coconut_typevar_M_2]) -> Metric[Vector[(_coconut.typing.Tuple[str, str, str, str, str, str, str, str, str]), _coconut_typevar_M_2]]:  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def vector(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('0 labels, metric')  #72 (line in Coconut source)
    def vector(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """
    vector :: Label l => l -> Metric m -> Metric (Vector l m)
    -- a metric like this one for each label, whose names these are:
    --  vector(("method", "status"), counter(Info("requests", "How many requests there were.")))
    """  #72 (line in Coconut source)



        _coconut_match_check_1 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        # (these say what Label does, but with it, pyright would take the names to
        # be the only values that the labels can have)
        if not _coconut_match_check_1:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("labels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("metric" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("labels")  #110 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("metric")  #110 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_match_temp_5  #110 (line in Coconut source)
                _coconut_match_set_name_metric = _coconut_match_temp_6  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #110 (line in Coconut source)
                metric = _coconut_match_set_name_metric  #110 (line in Coconut source)

                consume(map(_coconut_forward_compose(_coconut.operator.itemgetter((0)), _checked_key), labelPairs(labels, labels)))  #111 (line in Coconut source)

                @do  #113 (line in Coconut source)
                @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Vector": lambda: not TYPE_CHECKING and Vector, "T": lambda: not TYPE_CHECKING and T, "_coconut_typevar_M_2": lambda: not TYPE_CHECKING and _coconut_typevar_M_2, "SampleGroup": lambda: not TYPE_CHECKING and SampleGroup})  #114 (line in Coconut source)
                async def made() -> IO[(_coconut.typing.Tuple[Vector[T.Any, _coconut_typevar_M_2], IO[_coconut.typing.Sequence[SampleGroup]]])]:  #114 (line in Coconut source)
                    ref = await newIORef(frozendict())  #115 (line in Coconut source)
                    return pure((Vector(labels, metric, ref), _collected(labels, ref)))  #116 (line in Coconut source)


                return _coconut_tail_call_of(Metric)(made())  #118 (line in Coconut source)



        if _coconut_match_check_1 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def vector[M]', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #122 (line in Coconut source)

@do  #121 (line in Coconut source)
@_coconut_lazy_annotated  #122 (line in Coconut source)
async def _at(v: Vector[_coconut_typevar_L_1, _coconut_typevar_M_3], label: _coconut_typevar_L_1) -> IO[_coconut_typevar_M_3]:  #122 (line in Coconut source)
    """The metric for a label, which is made if there isn't one."""  #123 (line in Coconut source)
    known = (await readIORef(v.vectorState)).get(label)  #124 (line in Coconut source)
    if known is not None:  #125 (line in Coconut source)
        return pure(known[0])  #126 (line in Coconut source)
    made = await v.vectorMetric.construct  #127 (line in Coconut source)
    # (another thread could have made one by now)
    metric, _ = await atomicModifyIORef(  #129 (line in Coconut source)
        v.vectorState,  #130 (line in Coconut source)
        lambda metrics: (metrics, metrics[label]) if label in metrics else (  #131 (line in Coconut source)
            frozendict({**metrics, label: made}), made))  #132 (line in Coconut source)
    return pure(metric)  #135 (line in Coconut source)



_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def withLabel(v: Vector[_coconut_typevar_L_2, _coconut_typevar_M_4], label: _coconut_typevar_L_2, func: _coconut.typing.Callable[[_coconut_typevar_M_4], T.Any]) -> T.Any:  #138 (line in Coconut source)
    """
    withLabel :: (Label label, MonadMonitor m) => Vector label metric -> label -> (metric -> IO ()) -> m ()
    -- does something with the metric for a label, such as
    --  withLabel(requests, ("GET", "200"), incCounter)
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of((const(doIO((bind)(_at(v, label), (lambda metric: asIO(func(metric))))))))(labelPairs(v.vectorKeys, label))  # type: ignore  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLabel)  #138 (line in Coconut source)


_coconut_typevar_L_3 = _coconut.typing.TypeVar("_coconut_typevar_L_3", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def removeLabel(v: Vector[_coconut_typevar_L_3, T.Any], label: _coconut_typevar_L_3) -> T.Any:  #149 (line in Coconut source)
    """
    removeLabel :: (Label label, MonadMonitor m) => Vector label metric -> label -> m ()
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(doIO)(  #153 (line in Coconut source)
        atomicModifyIORef(  #154 (line in Coconut source)
            v.vectorState, lambda metrics: (frozendict(delete(label, metrics)), ())))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeLabel)  #149 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def clearLabels(v: Vector[T.Any, T.Any]) -> T.Any:  #160 (line in Coconut source)
    """
    clearLabels :: (Label label, MonadMonitor m) => Vector label metric -> m ()
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(doIO)(atomicModifyIORef(v.vectorState, lambda _: (frozendict(), ())))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearLabels)  #160 (line in Coconut source)


_coconut_typevar_L_4 = _coconut.typing.TypeVar("_coconut_typevar_L_4", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #168 (line in Coconut source)

@do  #167 (line in Coconut source)
@_coconut_lazy_annotated  #168 (line in Coconut source)
async def getVectorWith(v: Vector[_coconut_typevar_L_4, _coconut_typevar_M_5], func: _coconut.typing.Callable[[_coconut_typevar_M_5], IO[_coconut_typevar_A_0]]) -> IO[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_L_4, _coconut_typevar_A_0])]]:  #168 (line in Coconut source)
    """
    getVectorWith :: Vector label metric -> (metric -> IO a) -> IO [(label, a)]
    -- something about the metric for each label, such as
    --  getVectorWith(requests, getCounter)
    """  #173 (line in Coconut source)
    metrics = _by_label(await readIORef(v.vectorState))  #174 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda x: (label, x), func(metric))) for [label, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [metric, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #176 (line in Coconut source)
    else:  #175 (line in Coconut source)
        @_coconut_tco  #175 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #175 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_set_name_label = _coconut.unmatched  #175 (line in Coconut source)
                _coconut_match_set_name_metric = _coconut.unmatched  #175 (line in Coconut source)
                label = _coconut.unmatched  #176 (line in Coconut source)
                metric = _coconut.unmatched  #176 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, (metric, _)))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #175 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, (metric, _)))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
            _coconut_match_set_name_label = _coconut_match_temp_7[0]  #175 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #175 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, (metric, _)))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
            _coconut_match_set_name_metric = _coconut_match_temp_8[0]  #175 (line in Coconut source)
            if _coconut_match_kwargs:  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, (metric, _)))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
            label = _coconut_match_set_name_label  #175 (line in Coconut source)
            metric = _coconut_match_set_name_metric  #175 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #175 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, (metric, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda x: (label, x), func(metric))  #176 (line in Coconut source)

    return mapM(  #175 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(fmap(lambda x: (label, x), func(metric))) for [label, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [metric, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), metrics)  #176 (line in Coconut source)



__all__ = [  #180 (line in Coconut source)
    "Vector",  #181 (line in Coconut source)
    "vector",  #182 (line in Coconut source)
    "withLabel",  #183 (line in Coconut source)
    "removeLabel",  #184 (line in Coconut source)
    "clearLabels",  #185 (line in Coconut source)
    "getVectorWith"]  #186 (line in Coconut source)
