#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffbeccda

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/IMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.IMap (part of the brick package): maps from ints, for when many keys in
a row have the same value.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #15 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    class _coconut_data_fields_Run(_coconut.typing.Tuple['int', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
        __match_args__ = ('len', 'val')  #12 (line in Coconut source)
        def __new__(cls, len: 'int', val: '_coconut_typevar_A_0'):  #12 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #12 (line in Coconut source)
        @_coconut.property  #12 (line in Coconut source)
        def len(self) -> 'int':  #12 (line in Coconut source)
            raise _coconut.NotImplementedError()  #12 (line in Coconut source)
        @_coconut.property  #12 (line in Coconut source)
        def val(self) -> '_coconut_typevar_A_0':  #12 (line in Coconut source)
            raise _coconut.NotImplementedError()  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    class _coconut_data_fields_Run(_coconut.NamedTuple("Run", [("len", 'int'), ("val", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
        __slots__ = ()  #12 (line in Coconut source)
class Run(_coconut_data_fields_Run[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
    """data Run a = Run {len :: Int, val :: a} -- instance Functor, Foldable, Traversable -- how many keys, and their value"""  #13 (line in Coconut source)

    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('len', 'val')  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        len: int  #12 (line in Coconut source)
        val: _coconut_typevar_A_0  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (len, val,) = _coconut.data_field_getters(2)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Run[_coconut_typevar_B_0]:  #15 (line in Coconut source)
        return Run(self.len, func(self.val))  #15 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #17 (line in Coconut source)
        return [self.val,]  #17 (line in Coconut source)


    @_coconut_tco  #19 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  #19 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #19 (line in Coconut source)
            _coconut_partial(Run, self.len),  #20 (line in Coconut source)
            func(self.val))  #19 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('len', 'val'))  #19 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    _Runs = _coconut.TypeAliasType("_Runs", 'T.Tuple[(_coconut.typing.Tuple[int, Run[_coconut_typevar_A_1]]), ...]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _Runs = _coconut_type_alias('_Runs', 'T.Tuple[(_coconut.typing.Tuple[int, Run[_coconut_typevar_A_1]]), ...]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #24 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_IMap(_coconut.typing.Tuple['_Runs[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #27 (line in Coconut source)
        __match_args__ = ('runs',)  #27 (line in Coconut source)
        def __new__(cls, runs: '_Runs[_coconut_typevar_A_2]'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def runs(self) -> '_Runs[_coconut_typevar_A_2]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_IMap(_coconut.NamedTuple("IMap", [("runs", '_Runs[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class IMap(_coconut_data_fields_IMap[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #27 (line in Coconut source)
    """newtype IMap a; instance Eq, Functor IMap -- its runs, in order, which don't overlap"""  #28 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('runs',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        runs: _Runs[_coconut_typevar_A_2]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runs,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __fmap__(  #30 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1]) -> IMap[_coconut_typevar_B_1]:  #31 (line in Coconut source)
        return IMap(tuple(  #30 (line in Coconut source)
            ((k, Run(run.len, func(run.val))) for k, run in self.runs)))  #31 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #34 (line in Coconut source)
        return ((_coconut.isinstance)(other, IMap) and _joined(self.runs) == _joined(other.runs))  #35 (line in Coconut source)


    def __hash__(self) -> int:  #38 (line in Coconut source)
        return hash(_joined(self.runs))  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runs',))  #38 (line in Coconut source)

def _joined(runs: _Runs[T.Any]) -> _Runs[T.Any]:  #41 (line in Coconut source)
    """With runs of the same value that touch as one."""  #42 (line in Coconut source)

    def add(done: _Runs[T.Any], item: (_coconut.typing.Tuple[int, Run[T.Any]])) -> _Runs[T.Any]:  #44 (line in Coconut source)
        k, run = item  #45 (line in Coconut source)
        _coconut_case_match_to_0 = done  #46 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #47 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #47 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #47 (line in Coconut source)
            _coconut_match_set_name_before = _coconut.unmatched  #47 (line in Coconut source)
            j = _coconut.unmatched  #47 (line in Coconut source)
            n = _coconut.unmatched  #47 (line in Coconut source)
            before = _coconut.unmatched  #47 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #47 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_0) is not _coconut.list else _coconut_case_match_to_0  #47 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_0) >= 1:  #47 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[-1]  #47 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #47 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_1[0]  #47 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[1]  #47 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_0[:-1]  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Run):  #47 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Run and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Run, 'Run', 2)  #47 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_3  #47 (line in Coconut source)
                        if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[1] == run.val):  #47 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_4[0]  #47 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #47 (line in Coconut source)
        if _coconut_case_match_check_0:  #47 (line in Coconut source)
            j = _coconut_match_set_name_j  #47 (line in Coconut source)
            n = _coconut_match_set_name_n  #47 (line in Coconut source)
            before = _coconut_match_set_name_before  #47 (line in Coconut source)
        if _coconut_case_match_check_0 and not (j + n == k):  #47 (line in Coconut source)
            _coconut_case_match_check_0 = False  #47 (line in Coconut source)

        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #47 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (*before, (j, Run(n, ==run.val)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                assert j + n == k  #47 (line in Coconut source)
            return (*before, (j, Run(n + run.len, run.val)))  #48 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #49 (line in Coconut source)
            return (*done, item)  #50 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"_Runs": lambda: _Runs, "T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Run": lambda: Run})  #44 (line in Coconut source)


    return reduce(add, runs, ())  #52 (line in Coconut source)


#: empty :: IMap a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #41 (line in Coconut source)


empty: IMap[T.Any] = IMap(())  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


def null(m: IMap[T.Any]) -> bool:  #59 (line in Coconut source)
    """null :: IMap a -> Bool"""  #60 (line in Coconut source)
    return not m.runs  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #59 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #64 (line in Coconut source)

def singleton(k: int, run: Run[_coconut_typevar_A_3]) -> IMap[_coconut_typevar_A_3]:  #64 (line in Coconut source)
    """singleton :: Int -> Run a -> IMap a"""  #65 (line in Coconut source)
    return IMap(((k, run),)) if run.len >= 1 else empty  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #64 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #69 (line in Coconut source)

def _between(low: _coconut.typing.Optional[int], high: _coconut.typing.Optional[int], runs: _Runs[_coconut_typevar_A_4]) -> _Runs[_coconut_typevar_A_4]:  #69 (line in Coconut source)
    """The keys from one up to another."""  #70 (line in Coconut source)
    return tuple(  #71 (line in Coconut source)
        ((first, Run(last - first, run.val))  #72 (line in Coconut source)
        for k, run in runs  #73 (line in Coconut source)
        for first, last in [(  #74 (line in Coconut source)
            k if low is None else max(k, low),  #75 (line in Coconut source)
            k + run.len if high is None else min(k + run.len, high)),]  #76 (line in Coconut source)
        if last > first))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #69 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #82 (line in Coconut source)

def insert(k: int, run: Run[_coconut_typevar_A_5], m: IMap[_coconut_typevar_A_5]) -> IMap[_coconut_typevar_A_5]:  #82 (line in Coconut source)
    """insert :: Int -> Run a -> IMap a -> IMap a -- in place of the keys that it has"""  #83 (line in Coconut source)
    return m if run.len < 1 else IMap((  #84 (line in Coconut source)
        *_between(None, k, m.runs), (k, run), *_between(k + run.len, None, m.runs)))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #82 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #89 (line in Coconut source)

def delete(k: int, run: Run[T.Any], m: IMap[_coconut_typevar_A_6]) -> IMap[_coconut_typevar_A_6]:  #89 (line in Coconut source)
    """delete :: Int -> Run ignored -> IMap a -> IMap a"""  #90 (line in Coconut source)
    return (  #91 (line in Coconut source)
        m  #92 (line in Coconut source)
        if run.len < 1  #93 (line in Coconut source)
        else IMap(_between(None, k, m.runs) + _between(k + run.len, None, m.runs)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #89 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #98 (line in Coconut source)

def restrict(k: int, run: Run[T.Any], m: IMap[_coconut_typevar_A_7]) -> IMap[_coconut_typevar_A_7]:  #98 (line in Coconut source)
    """restrict :: Int -> Run ignored -> IMap a -> IMap a -- only those keys"""  #99 (line in Coconut source)
    return IMap(_between(k, k + run.len, m.runs)) if m.runs else m  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrict)  #98 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #103 (line in Coconut source)

def lookup(k: int, m: IMap[_coconut_typevar_A_8]) -> Maybe[_coconut_typevar_A_8]:  #103 (line in Coconut source)
    """lookup :: Int -> IMap a -> Maybe a"""  #104 (line in Coconut source)
    return next((Just(run.val) for j, run in m.runs if j <= k < j + run.len), nothing)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #103 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #108 (line in Coconut source)

def splitLE(k: int, m: IMap[_coconut_typevar_A_9]) -> (_coconut.typing.Tuple[IMap[_coconut_typevar_A_9], IMap[_coconut_typevar_A_9]]):  #108 (line in Coconut source)
    """splitLE :: Int -> IMap a -> (IMap a, IMap a) -- the keys up to this one, and those after it"""  #109 (line in Coconut source)
    return (IMap(_between(None, k + 1, m.runs)), IMap(_between(k + 1, None, m.runs)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLE)  #108 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #113 (line in Coconut source)

def intersectionWith(func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: IMap[_coconut_typevar_A_10], ys: IMap[_coconut_typevar_B_2]) -> IMap[_coconut_typevar_C_0]:  #113 (line in Coconut source)
    """intersectionWith :: (a -> b -> c) -> IMap a -> IMap b -> IMap c"""  #114 (line in Coconut source)
    return IMap(_merge(func, xs.runs, ys.runs, ()))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #113 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _merge(  #118 (line in Coconut source)
    func: T.Any,  #119 (line in Coconut source)
    xs: _Runs[T.Any],  #120 (line in Coconut source)
    ys: _Runs[T.Any],  #121 (line in Coconut source)
    done: _Runs[T.Any]  #122 (line in Coconut source)
    ) -> _Runs[T.Any]:  #123 (line in Coconut source)
    while True:  #118 (line in Coconut source)
        if not xs or not ys:  #124 (line in Coconut source)
            return done  #125 (line in Coconut source)
        (i, x), (j, y) = xs[0], ys[0]  #126 (line in Coconut source)
        x_end, y_end = i + x.len, j + y.len  #127 (line in Coconut source)
        first, last = max(i, j), min(x_end, y_end)  #128 (line in Coconut source)
        found = ((first, Run(last - first, func(x.val, y.val))),) if last > first else ()  #129 (line in Coconut source)
        try:  #130 (line in Coconut source)
            _coconut_tre_check_0 = _merge is _coconut_recursive_func_0  #130 (line in Coconut source)
        except _coconut.NameError:  #130 (line in Coconut source)
            _coconut_tre_check_0 = False  #130 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #130 (line in Coconut source)
            (func, xs, ys, done,) = (  #130 (line in Coconut source)
                func,  #131 (line in Coconut source)
                xs[1:] if x_end <= y_end else xs,  #132 (line in Coconut source)
                ys[1:] if y_end <= x_end else ys,  #133 (line in Coconut source)
                done + found,)  #134 (line in Coconut source)
            continue  #130 (line in Coconut source)
        else:  #130 (line in Coconut source)
            return _coconut_tail_call_of(_merge)(  #130 (line in Coconut source)
                func,  #131 (line in Coconut source)
                xs[1:] if x_end <= y_end else xs,  #132 (line in Coconut source)
                ys[1:] if y_end <= x_end else ys,  #133 (line in Coconut source)
                done + found)  #134 (line in Coconut source)
        return None  #118 (line in Coconut source)


_coconut_recursive_func_0 = _merge  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #118 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #138 (line in Coconut source)

def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_11], Maybe[_coconut_typevar_B_3]], m: IMap[_coconut_typevar_A_11]) -> IMap[_coconut_typevar_B_3]:  #138 (line in Coconut source)
    """mapMaybe :: (a -> Maybe b) -> IMap a -> IMap b"""  #139 (line in Coconut source)
    return IMap(tuple(  #140 (line in Coconut source)
        ((k, Run(run.len, found.x))  #141 (line in Coconut source)
        for k, run in m.runs  #142 (line in Coconut source)
        for found in [func(run.val),] if  #143 (line in Coconut source)
        (isinstance)(found, Just))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #138 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #148 (line in Coconut source)

def addToKeys(n: int, m: IMap[_coconut_typevar_A_12]) -> IMap[_coconut_typevar_A_12]:  #148 (line in Coconut source)
    """addToKeys :: Int -> IMap a -> IMap a"""  #149 (line in Coconut source)
    return IMap(tuple(((k + n, run) for k, run in m.runs))) if m.runs else m  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addToKeys)  #148 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #153 (line in Coconut source)

def unsafeUnion(xs: IMap[_coconut_typevar_A_13], ys: IMap[_coconut_typevar_A_13]) -> IMap[_coconut_typevar_A_13]:  #153 (line in Coconut source)
    """unsafeUnion :: IMap a -> IMap a -> IMap a -- of maps with none of the same keys"""  #154 (line in Coconut source)
    return (  #155 (line in Coconut source)
        IMap(tuple(sorted(xs.runs + ys.runs, key=_coconut.operator.itemgetter((0)))))  #156 (line in Coconut source)
        if xs.runs and ys.runs  #157 (line in Coconut source)
        else xs  #158 (line in Coconut source)
        if xs.runs  #159 (line in Coconut source)
        else ys)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeUnion)  #153 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #164 (line in Coconut source)

def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Run[_coconut_typevar_A_14]])]) -> IMap[_coconut_typevar_A_14]:  #164 (line in Coconut source)
    """fromList :: [(Int, Run a)] -> IMap a"""  #165 (line in Coconut source)
    return reduce(lambda m, item: insert(item[0], item[1], m), items, empty)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #164 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #169 (line in Coconut source)

def unsafeToAscList(m: IMap[_coconut_typevar_A_15]) -> T.List[(_coconut.typing.Tuple[int, Run[_coconut_typevar_A_15]])]:  #169 (line in Coconut source)
    """unsafeToAscList :: IMap a -> [(Int, Run a)]"""  #170 (line in Coconut source)
    return list(m.runs)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeToAscList)  #169 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "Run",  #175 (line in Coconut source)
    "IMap",  #176 (line in Coconut source)
    "empty",  #177 (line in Coconut source)
    "null",  #178 (line in Coconut source)
    "singleton",  #179 (line in Coconut source)
    "insert",  #180 (line in Coconut source)
    "delete",  #181 (line in Coconut source)
    "restrict",  #182 (line in Coconut source)
    "lookup",  #183 (line in Coconut source)
    "splitLE",  #184 (line in Coconut source)
    "intersectionWith",  #185 (line in Coconut source)
    "mapMaybe",  #186 (line in Coconut source)
    "addToKeys",  #187 (line in Coconut source)
    "unsafeUnion",  #188 (line in Coconut source)
    "fromList",  #189 (line in Coconut source)
    "unsafeToAscList"]  #190 (line in Coconut source)
