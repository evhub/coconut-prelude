#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb9256b1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Machine/Wye.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Wye: machines with two inputs, which can wait for either.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #23 (line in Coconut source)
class _coconut_union_Y_(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #23 (line in Coconut source)
    """
    data Y a b c where
        X :: Y a b a
        Y :: Y a b b
        Z :: Y a b (Either a b)
    -- what a Wye asks for: its next left input, its next right one, or either
    """  #30 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Y_[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Y_[_coconut.typing.Any, _coconut.typing.Any]]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('X_', 'YY_', 'Z_')  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Y_ = _coconut.class_named(_coconut_py_str('Y_'))(_coconut_union_Y_)  #23 (line in Coconut source)
class X_(_coconut_union_Y_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("X_", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class YY_(_coconut_union_Y_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("YY_", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class Z_(_coconut_union_Y_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("Z_", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)



#: X :: Y a b a
if TYPE_CHECKING:  #23 (line in Coconut source)
    Y_: _coconut.typing.TypeAlias = _coconut.typing.Union[X_[_coconut_typevar_A_0, _coconut_typevar_B_0], YY_[_coconut_typevar_A_0, _coconut_typevar_B_0], Z_[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_Y_.__union_variants__ = (X_, YY_, Z_)  #23 (line in Coconut source)
    _coconut_union_Y_.__union__ = _coconut_union_Y_  #23 (line in Coconut source)
    Y_ = _coconut_union_Y_  #23 (line in Coconut source)

X: Y_[T.Any, T.Any] = X_()  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
#: Y :: Y a b b
Y: Y_[T.Any, T.Any] = YY_()  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
#: Z :: Y a b (Either a b)
Z: Y_[T.Any, T.Any] = Z_()  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)

#: type Wye a b c = Machine (Y a b) c
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #44 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    Wye = _coconut.TypeAliasType("Wye", 'MachineT[Y_[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_0]', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_0,))  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    Wye = _coconut_type_alias('Wye', 'MachineT[Y_[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_0]', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_0,))  #44 (line in Coconut source)

#: type WyeT m a b c = MachineT m (Y a b) c
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    WyeT = _coconut.TypeAliasType("WyeT", 'MachineT[Y_[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_1]', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_1,))  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    WyeT = _coconut_type_alias('WyeT', 'MachineT[Y_[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_1]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_1,))  #46 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #47 (line in Coconut source)



@_coconut_tco  #50 (line in Coconut source)
def wye(ma: _M, mb: _M, m: _M) -> _M:  #50 (line in Coconut source)
    """
    wye :: Monad m => ProcessT m a a' -> ProcessT m b b' -> WyeT m a' b' c -> WyeT m a b c
    -- does something to each of a Wye's inputs
    """  #54 (line in Coconut source)
    _coconut_case_match_to_0 = force(m)  #55 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #56 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #56 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #56 (line in Coconut source)
        x = _coconut.unmatched  #56 (line in Coconut source)
        rest = _coconut.unmatched  #56 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #56 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #56 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #56 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #56 (line in Coconut source)
            _coconut_case_match_check_0 = True  #56 (line in Coconut source)
    if _coconut_case_match_check_0:  #56 (line in Coconut source)
        x = _coconut_match_set_name_x  #56 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: wye(ma, mb, rest)))  #57 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #58 (line in Coconut source)
            action = _coconut.unmatched  #58 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #58 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #58 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_1[0]  #58 (line in Coconut source)
                _coconut_case_match_check_0 = True  #58 (line in Coconut source)
        if _coconut_case_match_check_0:  #58 (line in Coconut source)
            action = _coconut_match_set_name_action  #58 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #58 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(wye, ma, mb))  #59 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #60 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut.unmatched  #60 (line in Coconut source)
            _coconut_match_set_name_side = _coconut.unmatched  #60 (line in Coconut source)
            waiting = _coconut.unmatched  #60 (line in Coconut source)
            side = _coconut.unmatched  #60 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #60 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_case_match_to_0  #60 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #60 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #60 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_temp_2[1]  #60 (line in Coconut source)
                _coconut_case_match_check_0 = True  #60 (line in Coconut source)
        if _coconut_case_match_check_0:  #60 (line in Coconut source)
            waiting = _coconut_match_set_name_waiting  #60 (line in Coconut source)
            side = _coconut_match_set_name_side  #60 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #60 (line in Coconut source)
            if side == Z:  #63 (line in Coconut source)
                return _coconut_tail_call_of(_either)(force(ma), mb, waiting)  #62 (line in Coconut source)
            return _coconut_tail_call_of(_one)(ma, mb, waiting, side == X)  #64 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
        return stopped  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wye)  #50 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _one(ma: _M, mb: _M, waiting: T.Any, on_left: bool) -> _M:  #70 (line in Coconut source)
    """A wye that's waiting for one of its inputs."""  #71 (line in Coconut source)
    again = (lambda new: wye(new, mb, waiting)) if on_left else (lambda new: wye(ma, new, waiting))  #72 (line in Coconut source)
    _coconut_case_match_to_1 = force(ma if on_left else mb)  #73 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #74 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #74 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #74 (line in Coconut source)
        x = _coconut.unmatched  #74 (line in Coconut source)
        rest = _coconut.unmatched  #74 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #74 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #74 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #74 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #74 (line in Coconut source)
            _coconut_case_match_check_1 = True  #74 (line in Coconut source)
    if _coconut_case_match_check_1:  #74 (line in Coconut source)
        x = _coconut_match_set_name_x  #74 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #74 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #74 (line in Coconut source)
        return _coconut_tail_call_of(wye)(rest if on_left else ma, mb if on_left else rest, waiting.func(x))  #75 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #76 (line in Coconut source)
            _coconut_match_set_name_use = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_or_else = _coconut.unmatched  #76 (line in Coconut source)
            use = _coconut.unmatched  #76 (line in Coconut source)
            or_else = _coconut.unmatched  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #76 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_4[0]  #76 (line in Coconut source)
                _coconut_match_set_name_or_else = _coconut_match_temp_4[2]  #76 (line in Coconut source)
                _coconut_case_match_check_1 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_1:  #76 (line in Coconut source)
            use = _coconut_match_set_name_use  #76 (line in Coconut source)
            or_else = _coconut_match_set_name_or_else  #76 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #76 (line in Coconut source)
            return _coconut_tail_call_of(Await)(  #77 (line in Coconut source)
                lambda x: again(use(x)), X if on_left else Y, Later(lambda: again(or_else)))  #78 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #80 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #80 (line in Coconut source)
            action = _coconut.unmatched  #80 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #80 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #80 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_5[0]  #80 (line in Coconut source)
                _coconut_case_match_check_1 = True  #80 (line in Coconut source)
        if _coconut_case_match_check_1:  #80 (line in Coconut source)
            action = _coconut_match_set_name_action  #80 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #80 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, again)  #81 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #82 (line in Coconut source)
        return _coconut_tail_call_of(wye)(  #83 (line in Coconut source)
            stopped if on_left else ma, mb if on_left else stopped, waiting.otherwise)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #70 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _either(ma: _M, mb: _M, waiting: T.Any) -> _M:  #88 (line in Coconut source)
        """A wye that's waiting for either of its inputs, given what they're doing (the right one, once it's needed)."""  #88 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        if _coconut.isinstance(ma, Yield):  #91 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Yield)(ma))[0]  #91 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Yield)(ma))[1]  #91 (line in Coconut source)
            return wye(rest, mb, waiting.func(Left(x)))  #91 (line in Coconut source)
        if _coconut.isinstance(ma, Acting):  #92 (line in Coconut source)
            action = _coconut.data_fields_tuple(_coconut.fields_of(Acting)(ma))[0]  #92 (line in Coconut source)
            return acting(action, _coconut_complex_partial(wye, {1: mb, 2: waiting}, 3, ()))  #92 (line in Coconut source)
        return _neither(ma, force(mb), waiting)  #93 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('0 ma, mb, waiting', {"ma": '_M', "mb": '_M', "waiting": 'T.Any', "return": '_M'})  #88 (line in Coconut source)
    def _either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """A wye that's waiting for either of its inputs, given what they're doing (the right one, once it's needed)."""  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("mb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mb")  #91 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #91 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    _coconut_match_set_name_mb = _coconut_match_temp_7  #91 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_8  #91 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #91 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9[1]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #91 (line in Coconut source)
                        _coconut_match_check_0 = None  #91 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Yield, 'Yield', 2, ())  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #91 (line in Coconut source)
                mb = _coconut_match_set_name_mb  #91 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #91 (line in Coconut source)

                return _coconut_tail_call_of(wye)(rest, mb, waiting.func(Left(x)))  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("mb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mb")  #92 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #92 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_10, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    _coconut_match_set_name_mb = _coconut_match_temp_11  #92 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_12  #92 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_13[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #92 (line in Coconut source)
                        _coconut_match_check_0 = None  #92 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Acting, 'Acting', 1, ())  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                action = _coconut_match_set_name_action  #92 (line in Coconut source)
                mb = _coconut_match_set_name_mb  #92 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #92 (line in Coconut source)

                return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(wye, {1: mb, 2: waiting}, 3, ()))  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("ma" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("mb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ma")  #93 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mb")  #93 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #93 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_match_temp_14  #93 (line in Coconut source)
                _coconut_match_set_name_mb = _coconut_match_temp_15  #93 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_temp_16  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                ma = _coconut_match_set_name_ma  #93 (line in Coconut source)
                mb = _coconut_match_set_name_mb  #93 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #93 (line in Coconut source)

                return _coconut_tail_call_of(_neither)(ma, force(mb), waiting)  #93 (line in Coconut source)



        if not _coconut_match_check_0:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #88 (line in Coconut source)




if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def _neither(ma: _M, mb: _M, waiting: T.Any) -> _M:  #96 (line in Coconut source)
        """A wye that's waiting for either of its inputs, when the left one hasn't got anything."""  #96 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Await, 'Await', 3)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Await, 'Await', 3)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Await, 'Await', 3)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        if _coconut.isinstance(mb, Yield):  #99 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Yield)(mb))[0]  #99 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Yield)(mb))[1]  #99 (line in Coconut source)
            return wye(ma, rest, waiting.func(Right(_coconut_case_x_0)))  #99 (line in Coconut source)
        if _coconut.isinstance(mb, Acting):  #100 (line in Coconut source)
            action = _coconut.data_fields_tuple(_coconut.fields_of(Acting)(mb))[0]  #100 (line in Coconut source)
            return acting(action, _coconut_complex_partial(wye, {0: ma, 2: waiting}, 3, ()))  #100 (line in Coconut source)
        if _coconut.isinstance(ma, Await) and _coconut.isinstance(mb, Await):  #101 (line in Coconut source)
            _coconut_case_use_0 = _coconut.data_fields_tuple(_coconut.fields_of(Await)(ma))[0]  #101 (line in Coconut source)
            _coconut_case_or_else_0 = _coconut.data_fields_tuple(_coconut.fields_of(Await)(ma))[2]  #101 (line in Coconut source)
            _coconut_case_ma_0 = ma  #101 (line in Coconut source)
            use2 = _coconut.data_fields_tuple(_coconut.fields_of(Await)(mb))[0]  #101 (line in Coconut source)
            or_else2 = _coconut.data_fields_tuple(_coconut.fields_of(Await)(mb))[2]  #101 (line in Coconut source)
            _coconut_case_mb_0 = mb  #101 (line in Coconut source)
            return Await(  #101 (line in Coconut source)
                    (lambda x: wye(_coconut_case_use_0(x.x), _coconut_case_mb_0, waiting) if (isinstance)(x, Left) else wye(  #103 (line in Coconut source)
                        _coconut_case_ma_0, use2(x.x), waiting)),  #104 (line in Coconut source)
                Z,  #107 (line in Coconut source)
                Later(lambda: wye(_coconut_case_or_else_0, or_else2, waiting)))  #108 (line in Coconut source)
        if _coconut.isinstance(ma, Await):  #110 (line in Coconut source)
            _coconut_case_use_1 = _coconut.data_fields_tuple(_coconut.fields_of(Await)(ma))[0]  #110 (line in Coconut source)
            _coconut_case_or_else_1 = _coconut.data_fields_tuple(_coconut.fields_of(Await)(ma))[2]  #110 (line in Coconut source)
            return Await(  #111 (line in Coconut source)
                lambda x: wye(_coconut_case_use_1(x), stopped, waiting),  #112 (line in Coconut source)
                X,  #113 (line in Coconut source)
                Later(lambda: wye(_coconut_case_or_else_1, stopped, waiting)))  #114 (line in Coconut source)
        if _coconut.isinstance(mb, Await):  #116 (line in Coconut source)
            _coconut_case_use_2 = _coconut.data_fields_tuple(_coconut.fields_of(Await)(mb))[0]  #116 (line in Coconut source)
            _coconut_case_or_else_2 = _coconut.data_fields_tuple(_coconut.fields_of(Await)(mb))[2]  #116 (line in Coconut source)
            return Await(  #117 (line in Coconut source)
                lambda x: wye(stopped, _coconut_case_use_2(x), waiting),  #118 (line in Coconut source)
                Y,  #119 (line in Coconut source)
                Later(lambda: wye(stopped, _coconut_case_or_else_2, waiting)))  #120 (line in Coconut source)
        return wye(stopped, stopped, waiting.otherwise)  #122 (line in Coconut source)


else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('0 ma, mb, waiting', {"ma": '_M', "mb": '_M', "waiting": 'T.Any', "return": '_M'})  #96 (line in Coconut source)
    def _neither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """A wye that's waiting for either of its inputs, when the left one hasn't got anything."""  #96 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #96 (line in Coconut source)
        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ma" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #99 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #99 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_18  #99 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_19[1]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #99 (line in Coconut source)
                        _coconut_match_check_1 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, Yield, 'Yield', 2, ())  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                ma = _coconut_match_set_name_ma  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #99 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #99 (line in Coconut source)

                return _coconut_tail_call_of(wye)(ma, rest, waiting.func(Right(x)))  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ma" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #100 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #100 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_21  #100 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_22[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #100 (line in Coconut source)
                        _coconut_match_check_1 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, Acting, 'Acting', 1, ())  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                ma = _coconut_match_set_name_ma  #100 (line in Coconut source)
                action = _coconut_match_set_name_action  #100 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #100 (line in Coconut source)

                return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(wye, {0: ma, 2: waiting}, 3, ()))  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("ma" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("mb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ma")  #101 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mb")  #101 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #101 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_23, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await))) and (_coconut.isinstance(_coconut_match_temp_24, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await))):  #101 (line in Coconut source)
                    _coconut_match_set_name_ma = _coconut_match_temp_23  #101 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, Await, 'Await', 3)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    _coconut_match_set_name_mb = _coconut_match_temp_24  #101 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_24, Await, 'Await', 3)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_25  #101 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #101 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_26[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_26[2]  #101 (line in Coconut source)
                        _coconut_match_set_name_use2 = _coconut_match_temp_27[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_or_else2 = _coconut_match_temp_27[2]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #101 (line in Coconut source)
                        _coconut_match_check_1 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, Await, 'Await', 3, ())  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                ma = _coconut_match_set_name_ma  #101 (line in Coconut source)
                use = _coconut_match_set_name_use  #101 (line in Coconut source)
                or_else = _coconut_match_set_name_or_else  #101 (line in Coconut source)
                mb = _coconut_match_set_name_mb  #101 (line in Coconut source)
                use2 = _coconut_match_set_name_use2  #101 (line in Coconut source)
                or_else2 = _coconut_match_set_name_or_else2  #101 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #101 (line in Coconut source)

                return _coconut_tail_call_of(Await)(  #101 (line in Coconut source)
                        (lambda x: wye(use(x.x), mb, waiting) if (isinstance)(x, Left) else wye(  #103 (line in Coconut source)
                            ma, use2(x.x), waiting)),  #104 (line in Coconut source)
                    Z,  #107 (line in Coconut source)
                    Later(lambda: wye(or_else, or_else2, waiting)))  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #110 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Await, 'Await', 3)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_29  #110 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_30[0]  #110 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_30[2]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_1 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #110 (line in Coconut source)
                        _coconut_match_check_1 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, Await, 'Await', 3, ())  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                use = _coconut_match_set_name_use  #110 (line in Coconut source)
                or_else = _coconut_match_set_name_or_else  #110 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #110 (line in Coconut source)

                return _coconut_tail_call_of(Await)(  #111 (line in Coconut source)
                    lambda x: wye(use(x), stopped, waiting),  #112 (line in Coconut source)
                    X,  #113 (line in Coconut source)
                    Later(lambda: wye(or_else, stopped, waiting)))  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #116 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #116 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Await, 'Await', 3)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_32  #116 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_33[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_33[2]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #116 (line in Coconut source)
                        _coconut_match_check_1 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, Await, 'Await', 3, ())  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                use = _coconut_match_set_name_use  #116 (line in Coconut source)
                or_else = _coconut_match_set_name_or_else  #116 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #116 (line in Coconut source)

                return _coconut_tail_call_of(Await)(  #117 (line in Coconut source)
                    lambda x: wye(stopped, use(x), waiting),  #118 (line in Coconut source)
                    Y,  #119 (line in Coconut source)
                    Later(lambda: wye(stopped, or_else, waiting)))  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("waiting" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("waiting")  #122 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_temp_34  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #122 (line in Coconut source)

                return _coconut_tail_call_of(wye)(stopped, stopped, waiting.otherwise)  #122 (line in Coconut source)



        if not _coconut_match_check_1:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _neither', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #96 (line in Coconut source)




@_coconut_tco  #125 (line in Coconut source)
def addX(p: _M, m: _M) -> _M:  #125 (line in Coconut source)
    """
    addX :: Monad m => ProcessT m a b -> WyeT m b c d -> WyeT m a c d
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(wye)(p, echo, m)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addX)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def addY(p: _M, m: _M) -> _M:  #132 (line in Coconut source)
    """
    addY :: Monad m => ProcessT m b c -> WyeT m a c d -> WyeT m a b d
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(wye)(echo, p, m)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addY)  #132 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def capX(  #139 (line in Coconut source)
    s: MachineT[T.Any, _coconut_typevar_A_3],  #140 (line in Coconut source)
    m: MachineT[Y_[_coconut_typevar_A_3, _coconut_typevar_B_3], _coconut_typevar_C_2]  #141 (line in Coconut source)
    ) -> MachineT[Is[_coconut_typevar_B_3], _coconut_typevar_C_2]:  #142 (line in Coconut source)
    """
    capX :: Monad m => SourceT m a -> WyeT m a b c -> ProcessT m b c
    -- a process, from a Wye whose left inputs come from a source
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(process)(_coconut_partial(_capped, Right), addX(s, m))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capX)  #139 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def capY(  #150 (line in Coconut source)
    s: MachineT[T.Any, _coconut_typevar_B_4],  #151 (line in Coconut source)
    m: MachineT[Y_[_coconut_typevar_A_4, _coconut_typevar_B_4], _coconut_typevar_C_3]  #152 (line in Coconut source)
    ) -> MachineT[Is[_coconut_typevar_A_4], _coconut_typevar_C_3]:  #153 (line in Coconut source)
    """
    capY :: Monad m => SourceT m b -> WyeT m a b c -> ProcessT m a c
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(process)(_coconut_partial(_capped, Left), addY(s, m))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capY)  #150 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _capped(  #160 (line in Coconut source)
    side: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #161 (line in Coconut source)
    request: T.Any,  #162 (line in Coconut source)
    x: T.Any  #163 (line in Coconut source)
    ) -> T.Any:  #164 (line in Coconut source)
    if request == Z:  #164 (line in Coconut source)
        return _coconut_tail_call_of(side)(x)  #164 (line in Coconut source)
    return x  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_capped)  #160 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def capWye(  #167 (line in Coconut source)
    left: MachineT[T.Any, _coconut_typevar_A_5],  #168 (line in Coconut source)
    right: MachineT[T.Any, _coconut_typevar_B_5],  #169 (line in Coconut source)
    m: MachineT[Y_[_coconut_typevar_A_5, _coconut_typevar_B_5], _coconut_typevar_C_4]  #170 (line in Coconut source)
    ) -> MachineT[T.Any, _coconut_typevar_C_4]:  #171 (line in Coconut source)
    """
    capWye :: Monad m => SourceT m a -> SourceT m b -> WyeT m a b c -> SourceT m c
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(plug)(wye(left, right, m))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capWye)  #167 (line in Coconut source)


__all__ = [  #178 (line in Coconut source)
    "Y_",  #179 (line in Coconut source)
    "X",  #180 (line in Coconut source)
    "Y",  #181 (line in Coconut source)
    "Z",  #182 (line in Coconut source)
    "wye",  #183 (line in Coconut source)
    "addX",  #184 (line in Coconut source)
    "addY",  #185 (line in Coconut source)
    "capX",  #186 (line in Coconut source)
    "capY",  #187 (line in Coconut source)
    "capWye",  #188 (line in Coconut source)
    "Wye",  #189 (line in Coconut source)
    "WyeT",  #190 (line in Coconut source)
    "X_",  #191 (line in Coconut source)
    "YY_",  #192 (line in Coconut source)
    "Z_"]  #193 (line in Coconut source)
