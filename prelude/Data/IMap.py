#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x663f8ff9

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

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
    class _coconut_data_fields_Run(_coconut.typing.NamedTuple("Run", [("len", 'int'), ("val", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        len: int  #12 (line in Coconut source)
        val: _coconut_typevar_A_0  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (len, val,) = _coconut.data_field_getters(2)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Run[_coconut_typevar_B_0]:  #15 (line in Coconut source)
        return Run(self.len, func(self.val))  #15 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #17 (line in Coconut source)
        return [self.val,]  #17 (line in Coconut source)


    @_coconut_tco  #19 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  #19 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(Run, self.len), func(self.val))  #19 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('len', 'val'))  #19 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    _Runs = _coconut.TypeAliasType("_Runs", 'T.Tuple[(_coconut.typing.Tuple[int, Run[_coconut_typevar_A_1]]), ...]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _Runs = _coconut_type_alias('_Runs', 'T.Tuple[(_coconut.typing.Tuple[int, Run[_coconut_typevar_A_1]]), ...]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #22 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_IMap(_coconut.typing.Tuple['_Runs[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #25 (line in Coconut source)
        __match_args__ = ('runs',)  #25 (line in Coconut source)
        def __new__(cls, runs: '_Runs[_coconut_typevar_A_2]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def runs(self) -> '_Runs[_coconut_typevar_A_2]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_IMap(_coconut.typing.NamedTuple("IMap", [("runs", '_Runs[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class IMap(_coconut_data_fields_IMap[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #25 (line in Coconut source)
    """newtype IMap a; instance Eq, Functor IMap -- its runs, in order, which don't overlap"""  #26 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('runs',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        runs: _Runs[_coconut_typevar_A_2]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runs,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __fmap__(  #28 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1]) -> IMap[_coconut_typevar_B_1]:  #29 (line in Coconut source)
        return IMap(tuple(  #28 (line in Coconut source)
            ((k, Run(run.len, func(run.val))) for k, run in self.runs)))  #29 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #32 (line in Coconut source)
        return (isinstance)(other, IMap) and _joined(self.runs) == _joined(other.runs)  #32 (line in Coconut source)


    def __hash__(self) -> int:  #34 (line in Coconut source)
        return hash(_joined(self.runs))  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runs',))  #34 (line in Coconut source)

def _joined(runs: _Runs[T.Any]) -> _Runs[T.Any]:  #37 (line in Coconut source)
    """With runs of the same value that touch as one."""  #38 (line in Coconut source)

    def add(done: _Runs[T.Any], item: (_coconut.typing.Tuple[int, Run[T.Any]])) -> _Runs[T.Any]:  #40 (line in Coconut source)
        k, run = item  #41 (line in Coconut source)
        _coconut_case_match_to_0 = done  #42 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_sentinel  #43 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #43 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_sentinel  #43 (line in Coconut source)
            j = _coconut_sentinel  #43 (line in Coconut source)
            n = _coconut_sentinel  #43 (line in Coconut source)
            before = _coconut_sentinel  #43 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #43 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0)  #43 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_0) >= 1:  #43 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[-1]  #43 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #43 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_1[0]  #43 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[1]  #43 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_0[:-1]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Run):  #43 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Run and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Run, 'Run', 2)  #43 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_3  #43 (line in Coconut source)
                        if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[1] == run.val):  #43 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_4[0]  #43 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0:  #43 (line in Coconut source)
            j = _coconut_match_set_name_j  #43 (line in Coconut source)
            n = _coconut_match_set_name_n  #43 (line in Coconut source)
            before = _coconut_match_set_name_before  #43 (line in Coconut source)
        if _coconut_case_match_check_0 and not (j + n == k):  #43 (line in Coconut source)
            _coconut_case_match_check_0 = False  #43 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #43 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (*before, (j, Run(n, ==run.val))) if j + n == k:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                assert j + n == k  #43 (line in Coconut source)
            return (*before, (j, Run(n + run.len, run.val)))  #44 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
            return (*done, item)  #46 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"_Runs": lambda: _Runs, "T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Run": lambda: Run})  #40 (line in Coconut source)


    return reduce(add, runs, ())  #48 (line in Coconut source)


#: empty :: IMap a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #37 (line in Coconut source)


empty: IMap[T.Any] = IMap(())  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


def null(m: IMap[T.Any]) -> bool:  #55 (line in Coconut source)
    """null :: IMap a -> Bool"""  #56 (line in Coconut source)
    return not m.runs  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #55 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #60 (line in Coconut source)

def singleton(k: int, run: Run[_coconut_typevar_A_3]) -> IMap[_coconut_typevar_A_3]:  #60 (line in Coconut source)
    """singleton :: Int -> Run a -> IMap a"""  #61 (line in Coconut source)
    return IMap(((k, run),)) if run.len >= 1 else empty  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #60 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #65 (line in Coconut source)

def _between(low: _coconut.typing.Optional[int], high: _coconut.typing.Optional[int], runs: _Runs[_coconut_typevar_A_4]) -> _Runs[_coconut_typevar_A_4]:  #65 (line in Coconut source)
    """The keys from one up to another."""  #66 (line in Coconut source)
    return tuple(  #67 (line in Coconut source)
        ((first, Run(last - first, run.val))  #68 (line in Coconut source)
        for k, run in runs  #69 (line in Coconut source)
        for first, last in [(  #70 (line in Coconut source)
            k if low is None else max(k, low), k + run.len if high is None else min(k + run.len, high)),]  #71 (line in Coconut source)
        if last > first))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #65 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #77 (line in Coconut source)

def insert(k: int, run: Run[_coconut_typevar_A_5], m: IMap[_coconut_typevar_A_5]) -> IMap[_coconut_typevar_A_5]:  #77 (line in Coconut source)
    """insert :: Int -> Run a -> IMap a -> IMap a -- in place of the keys that it has"""  #78 (line in Coconut source)
    return m if run.len < 1 else IMap((  #79 (line in Coconut source)
        *_between(None, k, m.runs), (k, run), *_between(k + run.len, None, m.runs)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #77 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #84 (line in Coconut source)

def delete(k: int, run: Run[T.Any], m: IMap[_coconut_typevar_A_6]) -> IMap[_coconut_typevar_A_6]:  #84 (line in Coconut source)
    """delete :: Int -> Run ignored -> IMap a -> IMap a"""  #85 (line in Coconut source)
    return m if run.len < 1 else IMap(_between(None, k, m.runs) + _between(k + run.len, None, m.runs))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #84 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #89 (line in Coconut source)

def restrict(k: int, run: Run[T.Any], m: IMap[_coconut_typevar_A_7]) -> IMap[_coconut_typevar_A_7]:  #89 (line in Coconut source)
    """restrict :: Int -> Run ignored -> IMap a -> IMap a -- only those keys"""  #90 (line in Coconut source)
    return IMap(_between(k, k + run.len, m.runs)) if m.runs else m  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrict)  #89 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #94 (line in Coconut source)

def lookup(k: int, m: IMap[_coconut_typevar_A_8]) -> Maybe[_coconut_typevar_A_8]:  #94 (line in Coconut source)
    """lookup :: Int -> IMap a -> Maybe a"""  #95 (line in Coconut source)
    return next((Just(run.val) for j, run in m.runs if j <= k < j + run.len), nothing)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #94 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #99 (line in Coconut source)

def splitLE(k: int, m: IMap[_coconut_typevar_A_9]) -> (_coconut.typing.Tuple[IMap[_coconut_typevar_A_9], IMap[_coconut_typevar_A_9]]):  #99 (line in Coconut source)
    """splitLE :: Int -> IMap a -> (IMap a, IMap a) -- the keys up to this one, and those after it"""  #100 (line in Coconut source)
    return (IMap(_between(None, k + 1, m.runs)), IMap(_between(k + 1, None, m.runs)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLE)  #99 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #104 (line in Coconut source)

def intersectionWith(func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: IMap[_coconut_typevar_A_10], ys: IMap[_coconut_typevar_B_2]) -> IMap[_coconut_typevar_C_0]:  #104 (line in Coconut source)
    """intersectionWith :: (a -> b -> c) -> IMap a -> IMap b -> IMap c"""  #105 (line in Coconut source)
    return IMap(_merge(func, xs.runs, ys.runs, ()))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #104 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _merge(func: T.Any, xs: _Runs[T.Any], ys: _Runs[T.Any], done: _Runs[T.Any]) -> _Runs[T.Any]:  #109 (line in Coconut source)
    while True:  #109 (line in Coconut source)
        if not xs or not ys:  #110 (line in Coconut source)
            return done  #111 (line in Coconut source)
        (i, x), (j, y) = xs[0], ys[0]  #112 (line in Coconut source)
        x_end, y_end = i + x.len, j + y.len  #113 (line in Coconut source)
        first, last = max(i, j), min(x_end, y_end)  #114 (line in Coconut source)
        found = ((first, Run(last - first, func(x.val, y.val))),) if last > first else ()  #115 (line in Coconut source)
        try:  #116 (line in Coconut source)
            _coconut_tre_check_0 = _merge is _coconut_recursive_func_0  #116 (line in Coconut source)
        except _coconut.NameError:  #116 (line in Coconut source)
            _coconut_tre_check_0 = False  #116 (line in Coconut source)
        if _coconut_tre_check_0:  #116 (line in Coconut source)
            (func, xs, ys, done,) = (func, xs[1:] if x_end <= y_end else xs, ys[1:] if y_end <= x_end else ys, done + found,)  #116 (line in Coconut source)
            continue  #116 (line in Coconut source)
        else:  #116 (line in Coconut source)
            return _coconut_tail_call_of(_merge)(func, xs[1:] if x_end <= y_end else xs, ys[1:] if y_end <= x_end else ys, done + found)  #116 (line in Coconut source)
        return None  #109 (line in Coconut source)


_coconut_recursive_func_0 = _merge  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #109 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #119 (line in Coconut source)

def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_11], Maybe[_coconut_typevar_B_3]], m: IMap[_coconut_typevar_A_11]) -> IMap[_coconut_typevar_B_3]:  #119 (line in Coconut source)
    """mapMaybe :: (a -> Maybe b) -> IMap a -> IMap b"""  #120 (line in Coconut source)
    return IMap(tuple(  #121 (line in Coconut source)
        ((k, Run(run.len, found.x)) for k, run in m.runs for found in [func(run.val),] if (isinstance)(found, Just))))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #119 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #126 (line in Coconut source)

def addToKeys(n: int, m: IMap[_coconut_typevar_A_12]) -> IMap[_coconut_typevar_A_12]:  #126 (line in Coconut source)
    """addToKeys :: Int -> IMap a -> IMap a"""  #127 (line in Coconut source)
    return IMap(tuple(((k + n, run) for k, run in m.runs))) if m.runs else m  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addToKeys)  #126 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #131 (line in Coconut source)

def unsafeUnion(xs: IMap[_coconut_typevar_A_13], ys: IMap[_coconut_typevar_A_13]) -> IMap[_coconut_typevar_A_13]:  #131 (line in Coconut source)
    """unsafeUnion :: IMap a -> IMap a -> IMap a -- of maps with none of the same keys"""  #132 (line in Coconut source)
    return IMap(tuple(sorted(xs.runs + ys.runs, key=_coconut.operator.itemgetter((0))))) if xs.runs and ys.runs else xs if xs.runs else ys  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeUnion)  #131 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #136 (line in Coconut source)

def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Run[_coconut_typevar_A_14]])]) -> IMap[_coconut_typevar_A_14]:  #136 (line in Coconut source)
    """fromList :: [(Int, Run a)] -> IMap a"""  #137 (line in Coconut source)
    return reduce(lambda m, item: insert(item[0], item[1], m), items, empty)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #136 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #141 (line in Coconut source)

def unsafeToAscList(m: IMap[_coconut_typevar_A_15]) -> T.List[(_coconut.typing.Tuple[int, Run[_coconut_typevar_A_15]])]:  #141 (line in Coconut source)
    """unsafeToAscList :: IMap a -> [(Int, Run a)]"""  #142 (line in Coconut source)
    return list(m.runs)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeToAscList)  #141 (line in Coconut source)


__all__ = [  #146 (line in Coconut source)
    "Run",  #147 (line in Coconut source)
    "IMap",  #148 (line in Coconut source)
    "empty",  #149 (line in Coconut source)
    "null",  #150 (line in Coconut source)
    "singleton",  #151 (line in Coconut source)
    "insert",  #152 (line in Coconut source)
    "delete",  #153 (line in Coconut source)
    "restrict",  #154 (line in Coconut source)
    "lookup",  #155 (line in Coconut source)
    "splitLE",  #156 (line in Coconut source)
    "intersectionWith",  #157 (line in Coconut source)
    "mapMaybe",  #158 (line in Coconut source)
    "addToKeys",  #159 (line in Coconut source)
    "unsafeUnion",  #160 (line in Coconut source)
    "fromList",  #161 (line in Coconut source)
    "unsafeToAscList"]  #162 (line in Coconut source)
