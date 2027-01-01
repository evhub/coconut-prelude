#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f099df0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Machine/Tee.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Tee: machines with two inputs.

    run(capT(source("ab"), source([1, 2, 3]), zipping)) == [("a", 1), ("b", 2)]

A Tee chooses which input to wait for (in a plan, with awaits(L) or awaits(R)).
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #13 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #13 (line in Coconut source)
from prelude.Data.Machine.Plan import PlanT  #14 (line in Coconut source)
from prelude.Data.Machine.Plan import awaits  #14 (line in Coconut source)
from prelude.Data.Machine.Plan import repeatedly  #14 (line in Coconut source)
from prelude.Data.Machine.Plan import yield_  #14 (line in Coconut source)
from prelude.Data.Machine.Process import echo  #15 (line in Coconut source)
from prelude.Data.Machine.Source import plug  #16 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #17 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #17 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #17 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #17 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #17 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #17 (line in Coconut source)
from prelude.Data.Machine.Type import fit  #17 (line in Coconut source)
from prelude.Data.Machine.Type import force  #17 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #17 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
class _coconut_union_T_(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
    """
    data T a b c where
        L :: T a b a
        R :: T a b b
    -- what a Tee asks for: the next of its left or its right inputs
    """  #36 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_T_[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_T_[_coconut.typing.Any, _coconut.typing.Any]]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('Left_', 'Right_')  #30 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_T_ = _coconut.class_named(_coconut_py_str('T_'))(_coconut_union_T_)  #30 (line in Coconut source)
class Left_(_coconut_union_T_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("Left_", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class Right_(_coconut_union_T_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("Right_", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)



#: L :: T a b a
if TYPE_CHECKING:  #30 (line in Coconut source)
    T_: _coconut.typing.TypeAlias = _coconut.typing.Union[Left_[_coconut_typevar_A_0, _coconut_typevar_B_0], Right_[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_T_.__union_variants__ = (Left_, Right_)  #30 (line in Coconut source)
    _coconut_union_T_.__union__ = _coconut_union_T_  #30 (line in Coconut source)
    T_ = _coconut_union_T_  #30 (line in Coconut source)

L: T_[T.Any, T.Any] = Left_()  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
#: R :: T a b b
R: T_[T.Any, T.Any] = Right_()  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: type Tee a b c = Machine (T a b) c
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    Tee = _coconut.TypeAliasType("Tee", 'MachineT[T_[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_0]', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_0,))  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    Tee = _coconut_type_alias('Tee', 'MachineT[T_[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_0]', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_0,))  #47 (line in Coconut source)

#: type TeeT m a b c = MachineT m (T a b) c
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    TeeT = _coconut.TypeAliasType("TeeT", 'MachineT[T_[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_1]', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_1,))  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    TeeT = _coconut_type_alias('TeeT', 'MachineT[T_[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_1]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_1,))  #49 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #50 (line in Coconut source)



@_coconut_tco  #53 (line in Coconut source)
def tee(ma: _M, mb: _M, m: _M) -> _M:  #53 (line in Coconut source)
    """
    tee :: Monad m => ProcessT m a a' -> ProcessT m b b' -> TeeT m a' b' c -> TeeT m a b c
    -- does something to each of a Tee's inputs
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(ma, mb, m, True)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tee)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def teeT(m: _M, ma: _M, mb: _M) -> _M:  #61 (line in Coconut source)
    """
    teeT :: Monad m => TeeT m a b c -> MachineT m k a -> MachineT m k b -> MachineT m k c
    -- a machine from a Tee and two others that ask for the same sort of thing
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(ma, mb, m, False)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(teeT)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _joined(ma: _M, mb: _M, m: _M, sides: bool) -> _M:  #69 (line in Coconut source)
    """A Tee's machine, that asks for what its inputs do, or if sides, for its own inputs."""  #70 (line in Coconut source)
    _coconut_case_match_to_0 = force(m)  #71 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #72 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #72 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #72 (line in Coconut source)
        x = _coconut.unmatched  #72 (line in Coconut source)
        rest = _coconut.unmatched  #72 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #72 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #72 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #72 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #72 (line in Coconut source)
            _coconut_case_match_check_0 = True  #72 (line in Coconut source)
    if _coconut_case_match_check_0:  #72 (line in Coconut source)
        x = _coconut_match_set_name_x  #72 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: _joined(ma, mb, rest, sides)))  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #74 (line in Coconut source)
            action = _coconut.unmatched  #74 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #74 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #74 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_1[0]  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0:  #74 (line in Coconut source)
            action = _coconut_match_set_name_action  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(_joined, {0: ma, 1: mb, 3: sides}, 4, ()))  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_side = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #76 (line in Coconut source)
            waiting = _coconut.unmatched  #76 (line in Coconut source)
            func = _coconut.unmatched  #76 (line in Coconut source)
            side = _coconut.unmatched  #76 (line in Coconut source)
            otherwise = _coconut.unmatched  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #76 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_case_match_to_0  #76 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2[0]  #76 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_temp_2[1]  #76 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_2[2]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0:  #76 (line in Coconut source)
            waiting = _coconut_match_set_name_waiting  #76 (line in Coconut source)
            func = _coconut_match_set_name_func  #76 (line in Coconut source)
            side = _coconut_match_set_name_side  #76 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            on_left = side == L  #77 (line in Coconut source)
            again = (  #78 (line in Coconut source)
                (lambda new: _joined(new, mb, waiting, sides))  #79 (line in Coconut source)
                if on_left  #80 (line in Coconut source)
                else (lambda new: _joined(ma, new, waiting, sides)))  #81 (line in Coconut source)
            _coconut_case_match_to_1 = force(ma if on_left else mb)  #83 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #84 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #84 (line in Coconut source)
                _coconut_match_set_name_more = _coconut.unmatched  #84 (line in Coconut source)
                y = _coconut.unmatched  #84 (line in Coconut source)
                more = _coconut.unmatched  #84 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #84 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #84 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[0]  #84 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_3[1]  #84 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_case_match_check_1:  #84 (line in Coconut source)
                y = _coconut_match_set_name_y  #84 (line in Coconut source)
                more = _coconut_match_set_name_more  #84 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #84 (line in Coconut source)
                return _coconut_tail_call_of(_joined)(  #85 (line in Coconut source)
                    more if on_left else ma, mb if on_left else more, func(y), sides)  #86 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #88 (line in Coconut source)
                if TYPE_CHECKING:  #88 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #88 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut.unmatched  #88 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut.unmatched  #88 (line in Coconut source)
                    _coconut_match_set_name_or_else = _coconut.unmatched  #88 (line in Coconut source)
                    use = _coconut.unmatched  #88 (line in Coconut source)
                    request = _coconut.unmatched  #88 (line in Coconut source)
                    or_else = _coconut.unmatched  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #88 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_4[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_request = _coconut_match_temp_4[1]  #88 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_4[2]  #88 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #88 (line in Coconut source)
                if _coconut_case_match_check_1:  #88 (line in Coconut source)
                    use = _coconut_match_set_name_use  #88 (line in Coconut source)
                    request = _coconut_match_set_name_request  #88 (line in Coconut source)
                    or_else = _coconut_match_set_name_or_else  #88 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #88 (line in Coconut source)
                    return _coconut_tail_call_of(Await)(  #89 (line in Coconut source)
                        lambda x: again(use(x)),  #90 (line in Coconut source)
                        side if sides else request,  #91 (line in Coconut source)
                        Later(lambda: again(or_else)))  #92 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #94 (line in Coconut source)
                if TYPE_CHECKING:  #94 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #94 (line in Coconut source)
                    _coconut_match_set_name_input_action = _coconut.unmatched  #94 (line in Coconut source)
                    input_action = _coconut.unmatched  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #94 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_input_action = _coconut_match_temp_5[0]  #94 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_case_match_check_1:  #94 (line in Coconut source)
                    input_action = _coconut_match_set_name_input_action  #94 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #94 (line in Coconut source)
                    return _coconut_tail_call_of(acting)(input_action, again)  #95 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
                return _coconut_tail_call_of(_joined)(  #97 (line in Coconut source)
                    stopped if on_left else ma,  #98 (line in Coconut source)
                    mb if on_left else stopped,  #99 (line in Coconut source)
                    otherwise,  #100 (line in Coconut source)
                    sides)  #101 (line in Coconut source)
        else:  #103 (line in Coconut source)
            return stopped  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #69 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def addL(p: _M, m: _M) -> _M:  #107 (line in Coconut source)
    """
    addL :: Monad m => ProcessT m a b -> TeeT m b c d -> TeeT m a c d
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(tee)(p, echo, m)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addL)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def addR(p: _M, m: _M) -> _M:  #114 (line in Coconut source)
    """
    addR :: Monad m => ProcessT m b c -> TeeT m a c d -> TeeT m a b d
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(tee)(echo, p, m)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addR)  #114 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def capL(  #121 (line in Coconut source)
    s: MachineT[T.Any, _coconut_typevar_A_3],  #122 (line in Coconut source)
    m: MachineT[T_[_coconut_typevar_A_3, _coconut_typevar_B_3], _coconut_typevar_C_2]  #123 (line in Coconut source)
    ) -> MachineT[Is[_coconut_typevar_B_3], _coconut_typevar_C_2]:  #124 (line in Coconut source)
    """
    capL :: Monad m => SourceT m a -> TeeT m a b c -> ProcessT m b c
    -- a process, from a Tee whose left inputs come from a source
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(fit)(const(Refl), addL(s, m))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capL)  #121 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def capR(  #132 (line in Coconut source)
    s: MachineT[T.Any, _coconut_typevar_B_4],  #133 (line in Coconut source)
    m: MachineT[T_[_coconut_typevar_A_4, _coconut_typevar_B_4], _coconut_typevar_C_3]  #134 (line in Coconut source)
    ) -> MachineT[Is[_coconut_typevar_A_4], _coconut_typevar_C_3]:  #135 (line in Coconut source)
    """
    capR :: Monad m => SourceT m b -> TeeT m a b c -> ProcessT m a c
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(fit)(const(Refl), addR(s, m))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capR)  #132 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def capT(  #142 (line in Coconut source)
    left: MachineT[T.Any, _coconut_typevar_A_5],  #143 (line in Coconut source)
    right: MachineT[T.Any, _coconut_typevar_B_5],  #144 (line in Coconut source)
    m: MachineT[T_[_coconut_typevar_A_5, _coconut_typevar_B_5], _coconut_typevar_C_4]  #145 (line in Coconut source)
    ) -> MachineT[T.Any, _coconut_typevar_C_4]:  #146 (line in Coconut source)
    """
    capT :: Monad m => SourceT m a -> SourceT m b -> TeeT m a b c -> SourceT m c
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(plug)(tee(left, right, m))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capT)  #142 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def zipWithT(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_6], _coconut_typevar_C_5]) -> PlanT[T_[_coconut_typevar_A_6, _coconut_typevar_B_6], _coconut_typevar_C_5, Unit]:  #153 (line in Coconut source)
    """
    zipWithT :: (a -> b -> c) -> PlanT (T a b) c m ()
    -- the plan to do func once
    """  #157 (line in Coconut source)
    @do  #159 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PlanT": lambda: not TYPE_CHECKING and PlanT, "T_": lambda: not TYPE_CHECKING and T_, "_coconut_typevar_A_6": lambda: not TYPE_CHECKING and _coconut_typevar_A_6, "_coconut_typevar_B_6": lambda: not TYPE_CHECKING and _coconut_typevar_B_6, "_coconut_typevar_C_5": lambda: not TYPE_CHECKING and _coconut_typevar_C_5, "Unit": lambda: not TYPE_CHECKING and Unit})  #160 (line in Coconut source)
    async def _coconut_where_go_0() -> PlanT[T_[_coconut_typevar_A_6, _coconut_typevar_B_6], _coconut_typevar_C_5, Unit]:  #160 (line in Coconut source)
        x = await awaits(L)  #161 (line in Coconut source)
        y = await awaits(R)  #162 (line in Coconut source)
        return yield_(func(x, y))  #163 (line in Coconut source)



    return _coconut_tail_call_of(_coconut_where_go_0)()  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithT)  #153 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_7], _coconut_typevar_C_6]) -> MachineT[T_[_coconut_typevar_A_7, _coconut_typevar_B_7], _coconut_typevar_C_6]:  #166 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> Tee a b c
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(repeatedly)(zipWithT(func))  #170 (line in Coconut source)


#: zipping :: Tee a b (a, b)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #166 (line in Coconut source)


zipping: MachineT[T_[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])] = zipWith(lambda x, y: (x, y))  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)


__all__ = [  #177 (line in Coconut source)
    "T_",  #178 (line in Coconut source)
    "L",  #179 (line in Coconut source)
    "R",  #180 (line in Coconut source)
    "tee",  #181 (line in Coconut source)
    "teeT",  #182 (line in Coconut source)
    "addL",  #183 (line in Coconut source)
    "addR",  #184 (line in Coconut source)
    "capL",  #185 (line in Coconut source)
    "capR",  #186 (line in Coconut source)
    "capT",  #187 (line in Coconut source)
    "zipWithT",  #188 (line in Coconut source)
    "zipWith",  #189 (line in Coconut source)
    "zipping",  #190 (line in Coconut source)
    "Tee",  #191 (line in Coconut source)
    "TeeT",  #192 (line in Coconut source)
    "Left_",  #193 (line in Coconut source)
    "Right_"]  #194 (line in Coconut source)
