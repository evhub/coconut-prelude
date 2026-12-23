#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc5074432

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Machine/Wye.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Wye: machines with two inputs, which can wait for either.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #8 (line in Coconut source)
from prelude.Data.Machine.Process import echo  #9 (line in Coconut source)
from prelude.Data.Machine.Process import process  #9 (line in Coconut source)
from prelude.Data.Machine.Source import plug  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #11 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #11 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #11 (line in Coconut source)
from prelude.Data.Machine.Type import force  #11 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #14 (line in Coconut source)
class _coconut_union_Y_(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #14 (line in Coconut source)
    """
    data Y a b c where
        X :: Y a b a
        Y :: Y a b b
        Z :: Y a b (Either a b)
    -- what a Wye asks for: its next left input, its next right one, or either
    """  #21 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Y_[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Y_[_coconut.typing.Any, _coconut.typing.Any]]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('X_', 'YY_', 'Z_')  #14 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Y_'))(_coconut_union_Y_)  #14 (line in Coconut source)
class X_(_coconut_union_Y_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("X_", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class YY_(_coconut_union_Y_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("YY_", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class Z_(_coconut_union_Y_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("Z_", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)



#: X :: Y a b a
if TYPE_CHECKING:  #14 (line in Coconut source)
    Y_ = _coconut.typing.Union[X_[_coconut_typevar_A_0, _coconut_typevar_B_0], YY_[_coconut_typevar_A_0, _coconut_typevar_B_0], Z_[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_Y_.__union_variants__ = (X_, YY_, Z_)  #14 (line in Coconut source)
    _coconut_union_Y_.__union__ = _coconut_union_Y_  #14 (line in Coconut source)
    Y_ = _coconut_union_Y_  #14 (line in Coconut source)

X: Y_[T.Any, T.Any] = X_()  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
#: Y :: Y a b b
Y: Y_[T.Any, T.Any] = YY_()  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)
#: Z :: Y a b (Either a b)
Z: Y_[T.Any, T.Any] = Z_()  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)

#: type Wye a b c = Machine (Y a b) c
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    Wye = _coconut.TypeAliasType("Wye", 'MachineT[Y_[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_0]', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_0,))  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Wye = _coconut_type_alias('Wye', 'MachineT[Y_[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_0]', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_0,))  #35 (line in Coconut source)

#: type WyeT m a b c = MachineT m (Y a b) c
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    WyeT = _coconut.TypeAliasType("WyeT", 'MachineT[Y_[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_1]', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_1,))  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    WyeT = _coconut_type_alias('WyeT', 'MachineT[Y_[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_1]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_1,))  #37 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #38 (line in Coconut source)



@_coconut_tco  #41 (line in Coconut source)
def wye(ma: _M, mb: _M, m: _M) -> _M:  #41 (line in Coconut source)
    """
    wye :: Monad m => ProcessT m a a' -> ProcessT m b b' -> WyeT m a' b' c -> WyeT m a b c
    -- does something to each of a Wye's inputs
    """  #45 (line in Coconut source)
    _coconut_case_match_to_0 = force(m)  #46 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #47 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #47 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #47 (line in Coconut source)
        x = _coconut_sentinel  #47 (line in Coconut source)
        rest = _coconut_sentinel  #47 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #47 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #47 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #47 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #47 (line in Coconut source)
            _coconut_case_match_check_0 = True  #47 (line in Coconut source)
    if _coconut_case_match_check_0:  #47 (line in Coconut source)
        x = _coconut_match_set_name_x  #47 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #47 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: wye(ma, mb, rest)))  #48 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #49 (line in Coconut source)
        if TYPE_CHECKING:  #49 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #49 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #49 (line in Coconut source)
            action = _coconut_sentinel  #49 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #49 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #49 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_1[0]  #49 (line in Coconut source)
                _coconut_case_match_check_0 = True  #49 (line in Coconut source)
        if _coconut_case_match_check_0:  #49 (line in Coconut source)
            action = _coconut_match_set_name_action  #49 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #49 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(wye, ma, mb))  #50 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #51 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_sentinel  #51 (line in Coconut source)
            _coconut_match_set_name_side = _coconut_sentinel  #51 (line in Coconut source)
            waiting = _coconut_sentinel  #51 (line in Coconut source)
            side = _coconut_sentinel  #51 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await):  #51 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_case_match_to_0  #51 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #51 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #51 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_temp_2[1]  #51 (line in Coconut source)
                _coconut_case_match_check_0 = True  #51 (line in Coconut source)
        if _coconut_case_match_check_0:  #51 (line in Coconut source)
            waiting = _coconut_match_set_name_waiting  #51 (line in Coconut source)
            side = _coconut_match_set_name_side  #51 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
            if side == Z:  #52 (line in Coconut source)
                return _coconut_tail_call_of(_either)(force(ma), mb, waiting)  #52 (line in Coconut source)
            return _coconut_tail_call_of(_one)(ma, mb, waiting, side == X)  #52 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
        return stopped  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wye)  #41 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _one(ma: _M, mb: _M, waiting: T.Any, on_left: bool) -> _M:  #57 (line in Coconut source)
    """A wye that's waiting for one of its inputs."""  #58 (line in Coconut source)
    again = (lambda new: wye(new, mb, waiting)) if on_left else (lambda new: wye(ma, new, waiting))  #59 (line in Coconut source)
    _coconut_case_match_to_1 = force(ma if on_left else mb)  #60 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #61 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #61 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #61 (line in Coconut source)
        x = _coconut_sentinel  #61 (line in Coconut source)
        rest = _coconut_sentinel  #61 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Yield):  #61 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #61 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #61 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #61 (line in Coconut source)
            _coconut_case_match_check_1 = True  #61 (line in Coconut source)
    if _coconut_case_match_check_1:  #61 (line in Coconut source)
        x = _coconut_match_set_name_x  #61 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #61 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #61 (line in Coconut source)
        return _coconut_tail_call_of(wye)(rest if on_left else ma, mb if on_left else rest, waiting.func(x))  #62 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #63 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_match_set_name_or_else = _coconut_sentinel  #63 (line in Coconut source)
            use = _coconut_sentinel  #63 (line in Coconut source)
            or_else = _coconut_sentinel  #63 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Await):  #63 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #63 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #63 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_4[0]  #63 (line in Coconut source)
                _coconut_match_set_name_or_else = _coconut_match_temp_4[2]  #63 (line in Coconut source)
                _coconut_case_match_check_1 = True  #63 (line in Coconut source)
        if _coconut_case_match_check_1:  #63 (line in Coconut source)
            use = _coconut_match_set_name_use  #63 (line in Coconut source)
            or_else = _coconut_match_set_name_or_else  #63 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #63 (line in Coconut source)
            return _coconut_tail_call_of(Await)(lambda x: again(use(x)), X if on_left else Y, Later(lambda: again(or_else)))  #64 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #65 (line in Coconut source)
        if TYPE_CHECKING:  #65 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #65 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #65 (line in Coconut source)
            action = _coconut_sentinel  #65 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Acting):  #65 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #65 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_5[0]  #65 (line in Coconut source)
                _coconut_case_match_check_1 = True  #65 (line in Coconut source)
        if _coconut_case_match_check_1:  #65 (line in Coconut source)
            action = _coconut_match_set_name_action  #65 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #65 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, again)  #66 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #67 (line in Coconut source)
        return _coconut_tail_call_of(wye)(stopped if on_left else ma, mb if on_left else stopped, waiting.otherwise)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #57 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def _either(ma: _M, mb: _M, waiting: T.Any) -> _M:  #71 (line in Coconut source)
        """A wye that's waiting for either of its inputs, given what they're doing (the right one, once it's needed)."""  #71 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 ma, mb, waiting', {"ma": '_M', "mb": '_M', "waiting": 'T.Any', "return": '_M'})  #72 (line in Coconut source)
    def _either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """A wye that's waiting for either of its inputs, given what they're doing (the right one, once it's needed)."""  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #71 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_mb = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #74 (line in Coconut source)
                x = _coconut_sentinel  #74 (line in Coconut source)
                rest = _coconut_sentinel  #74 (line in Coconut source)
                mb = _coconut_sentinel  #74 (line in Coconut source)
                waiting = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("mb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mb")  #74 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Yield):  #74 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    _coconut_match_set_name_mb = _coconut_match_temp_7  #74 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_8  #74 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                x = _coconut_match_set_name_x  #74 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #74 (line in Coconut source)
                mb = _coconut_match_set_name_mb  #74 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #74 (line in Coconut source)

                return _coconut_tail_call_of(wye)(rest, mb, waiting.func(Left(x)))  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_mb = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #75 (line in Coconut source)
                action = _coconut_sentinel  #75 (line in Coconut source)
                mb = _coconut_sentinel  #75 (line in Coconut source)
                waiting = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("mb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mb")  #75 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Acting):  #75 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_10, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    _coconut_match_set_name_mb = _coconut_match_temp_11  #75 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_12  #75 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_13[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                action = _coconut_match_set_name_action  #75 (line in Coconut source)
                mb = _coconut_match_set_name_mb  #75 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #75 (line in Coconut source)

                return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(wye, {1: mb, 2: waiting}, 3, ()))  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_mb = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #76 (line in Coconut source)
                ma = _coconut_sentinel  #76 (line in Coconut source)
                mb = _coconut_sentinel  #76 (line in Coconut source)
                waiting = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("ma" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("mb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ma")  #76 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mb")  #76 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #76 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_match_temp_14  #76 (line in Coconut source)
                _coconut_match_set_name_mb = _coconut_match_temp_15  #76 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_temp_16  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                ma = _coconut_match_set_name_ma  #76 (line in Coconut source)
                mb = _coconut_match_set_name_mb  #76 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #76 (line in Coconut source)

                return _coconut_tail_call_of(_neither)(ma, force(mb), waiting)  #76 (line in Coconut source)



        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either:', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




if TYPE_CHECKING:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def _neither(ma: _M, mb: _M, waiting: T.Any) -> _M:  #79 (line in Coconut source)
        """A wye that's waiting for either of its inputs, when the left one hasn't got anything."""  #79 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_match_params('0 ma, mb, waiting', {"ma": '_M', "mb": '_M', "waiting": 'T.Any', "return": '_M'})  #80 (line in Coconut source)
    def _neither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """A wye that's waiting for either of its inputs, when the left one hasn't got anything."""  #79 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #79 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #82 (line in Coconut source)
                ma = _coconut_sentinel  #82 (line in Coconut source)
                x = _coconut_sentinel  #82 (line in Coconut source)
                rest = _coconut_sentinel  #82 (line in Coconut source)
                waiting = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ma" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #82 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Yield):  #82 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_18  #82 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_19[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                ma = _coconut_match_set_name_ma  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #82 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #82 (line in Coconut source)

                return _coconut_tail_call_of(wye)(ma, rest, waiting.func(Right(x)))  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #83 (line in Coconut source)
                ma = _coconut_sentinel  #83 (line in Coconut source)
                action = _coconut_sentinel  #83 (line in Coconut source)
                waiting = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ma" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #83 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Acting):  #83 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_21  #83 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_22[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                ma = _coconut_match_set_name_ma  #83 (line in Coconut source)
                action = _coconut_match_set_name_action  #83 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #83 (line in Coconut source)

                return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(wye, {0: ma, 2: waiting}, 3, ()))  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_or_else = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_mb = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_use2 = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_or_else2 = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #84 (line in Coconut source)
                ma = _coconut_sentinel  #84 (line in Coconut source)
                use = _coconut_sentinel  #84 (line in Coconut source)
                or_else = _coconut_sentinel  #84 (line in Coconut source)
                mb = _coconut_sentinel  #84 (line in Coconut source)
                use2 = _coconut_sentinel  #84 (line in Coconut source)
                or_else2 = _coconut_sentinel  #84 (line in Coconut source)
                waiting = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("ma" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("mb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ma")  #84 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mb")  #84 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #84 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_23, Await)) and (_coconut.isinstance(_coconut_match_temp_24, Await)):  #84 (line in Coconut source)
                    _coconut_match_set_name_ma = _coconut_match_temp_23  #84 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, Await, 'Await', 3)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    _coconut_match_set_name_mb = _coconut_match_temp_24  #84 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_24, Await, 'Await', 3)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_25  #84 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #84 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_26[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_26[2]  #84 (line in Coconut source)
                        _coconut_match_set_name_use2 = _coconut_match_temp_27[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_or_else2 = _coconut_match_temp_27[2]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                ma = _coconut_match_set_name_ma  #84 (line in Coconut source)
                use = _coconut_match_set_name_use  #84 (line in Coconut source)
                or_else = _coconut_match_set_name_or_else  #84 (line in Coconut source)
                mb = _coconut_match_set_name_mb  #84 (line in Coconut source)
                use2 = _coconut_match_set_name_use2  #84 (line in Coconut source)
                or_else2 = _coconut_match_set_name_or_else2  #84 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #84 (line in Coconut source)

                return _coconut_tail_call_of(Await)(  #84 (line in Coconut source)
                    (lambda x: wye(use(x.x), mb, waiting) if (isinstance)(x, Left) else wye(ma, use2(x.x), waiting)), Z,  #85 (line in Coconut source)
                    Later(lambda: wye(or_else, or_else2, waiting)))  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_or_else = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #88 (line in Coconut source)
                use = _coconut_sentinel  #88 (line in Coconut source)
                or_else = _coconut_sentinel  #88 (line in Coconut source)
                waiting = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Await):  #88 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Await, 'Await', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_29  #88 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_30[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_30[2]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                use = _coconut_match_set_name_use  #88 (line in Coconut source)
                or_else = _coconut_match_set_name_or_else  #88 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #88 (line in Coconut source)

                return _coconut_tail_call_of(Await)(lambda x: wye(use(x), stopped, waiting), X, Later(lambda: wye(or_else, stopped, waiting)))  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_or_else = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #90 (line in Coconut source)
                use = _coconut_sentinel  #90 (line in Coconut source)
                or_else = _coconut_sentinel  #90 (line in Coconut source)
                waiting = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #90 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Await):  #90 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Await, 'Await', 3)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_32  #90 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_33[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_33[2]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                use = _coconut_match_set_name_use  #90 (line in Coconut source)
                or_else = _coconut_match_set_name_or_else  #90 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #90 (line in Coconut source)

                return _coconut_tail_call_of(Await)(lambda x: wye(stopped, use(x), waiting), Y, Later(lambda: wye(stopped, or_else, waiting)))  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #92 (line in Coconut source)
                waiting = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #92 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_temp_34  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #92 (line in Coconut source)

                return _coconut_tail_call_of(wye)(stopped, stopped, waiting.otherwise)  #92 (line in Coconut source)



        if _coconut_match_check_1 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _neither:', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




@_coconut_tco  #95 (line in Coconut source)
def addX(p: _M, m: _M) -> _M:  #95 (line in Coconut source)
    """
    addX :: Monad m => ProcessT m a b -> WyeT m b c d -> WyeT m a c d
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(wye)(p, echo, m)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addX)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def addY(p: _M, m: _M) -> _M:  #102 (line in Coconut source)
    """
    addY :: Monad m => ProcessT m b c -> WyeT m a c d -> WyeT m a b d
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(wye)(echo, p, m)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addY)  #102 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def capX(s: MachineT[T.Any, _coconut_typevar_A_3], m: MachineT[Y_[_coconut_typevar_A_3, _coconut_typevar_B_3], _coconut_typevar_C_2]) -> MachineT[Is[_coconut_typevar_B_3], _coconut_typevar_C_2]:  #109 (line in Coconut source)
    """
    capX :: Monad m => SourceT m a -> WyeT m a b c -> ProcessT m b c
    -- a process, from a Wye whose left inputs come from a source
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(process)(_coconut_partial(_capped, Right), addX(s, m))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capX)  #109 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def capY(s: MachineT[T.Any, _coconut_typevar_B_4], m: MachineT[Y_[_coconut_typevar_A_4, _coconut_typevar_B_4], _coconut_typevar_C_3]) -> MachineT[Is[_coconut_typevar_A_4], _coconut_typevar_C_3]:  #117 (line in Coconut source)
    """
    capY :: Monad m => SourceT m b -> WyeT m a b c -> ProcessT m a c
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(process)(_coconut_partial(_capped, Left), addY(s, m))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capY)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _capped(side: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]], request: T.Any, x: T.Any) -> T.Any:  #124 (line in Coconut source)
    if request == Z:  #124 (line in Coconut source)
        return _coconut_tail_call_of(side)(x)  #124 (line in Coconut source)
    return x  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_capped)  #124 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def capWye(  #127 (line in Coconut source)
    left: MachineT[T.Any, _coconut_typevar_A_5], right: MachineT[T.Any, _coconut_typevar_B_5], m: MachineT[Y_[_coconut_typevar_A_5, _coconut_typevar_B_5], _coconut_typevar_C_4]  #128 (line in Coconut source)
    ) -> MachineT[T.Any, _coconut_typevar_C_4]:  #129 (line in Coconut source)
    """
    capWye :: Monad m => SourceT m a -> SourceT m b -> WyeT m a b c -> SourceT m c
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(plug)(wye(left, right, m))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capWye)  #127 (line in Coconut source)


__all__ = [  #136 (line in Coconut source)
    "Y_",  #137 (line in Coconut source)
    "X",  #138 (line in Coconut source)
    "Y",  #139 (line in Coconut source)
    "Z",  #140 (line in Coconut source)
    "wye",  #141 (line in Coconut source)
    "addX",  #142 (line in Coconut source)
    "addY",  #143 (line in Coconut source)
    "capX",  #144 (line in Coconut source)
    "capY",  #145 (line in Coconut source)
    "capWye",  #146 (line in Coconut source)
    "Wye",  #147 (line in Coconut source)
    "WyeT",  #148 (line in Coconut source)
    "X_",  #149 (line in Coconut source)
    "YY_",  #150 (line in Coconut source)
    "Z_"]  #151 (line in Coconut source)
