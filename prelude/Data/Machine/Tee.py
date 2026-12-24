#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x86149d64

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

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


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #20 (line in Coconut source)
class _coconut_union_T_(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #20 (line in Coconut source)
    """
    data T a b c where
        L :: T a b a
        R :: T a b b
    -- what a Tee asks for: the next of its left or its right inputs
    """  #26 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_T_[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_T_[_coconut.typing.Any, _coconut.typing.Any]]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('Left_', 'Right_')  #20 (line in Coconut source)
_coconut.class_named(_coconut_py_str('T_'))(_coconut_union_T_)  #20 (line in Coconut source)
class Left_(_coconut_union_T_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("Left_", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class Right_(_coconut_union_T_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("Right_", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)



#: L :: T a b a
if TYPE_CHECKING:  #20 (line in Coconut source)
    T_ = _coconut.typing.Union[Left_[_coconut_typevar_A_0, _coconut_typevar_B_0], Right_[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_T_.__union_variants__ = (Left_, Right_)  #20 (line in Coconut source)
    _coconut_union_T_.__union__ = _coconut_union_T_  #20 (line in Coconut source)
    T_ = _coconut_union_T_  #20 (line in Coconut source)

L: T_[T.Any, T.Any] = Left_()  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
#: R :: T a b b
R: T_[T.Any, T.Any] = Right_()  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)

#: type Tee a b c = Machine (T a b) c
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    Tee = _coconut.TypeAliasType("Tee", 'MachineT[T_[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_0]', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_0,))  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Tee = _coconut_type_alias('Tee', 'MachineT[T_[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_0]', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_0,))  #37 (line in Coconut source)

#: type TeeT m a b c = MachineT m (T a b) c
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    TeeT = _coconut.TypeAliasType("TeeT", 'MachineT[T_[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_1]', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_1,))  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    TeeT = _coconut_type_alias('TeeT', 'MachineT[T_[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_1]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_1,))  #39 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #40 (line in Coconut source)



@_coconut_tco  #43 (line in Coconut source)
def tee(ma: _M, mb: _M, m: _M) -> _M:  #43 (line in Coconut source)
    """
    tee :: Monad m => ProcessT m a a' -> ProcessT m b b' -> TeeT m a' b' c -> TeeT m a b c
    -- does something to each of a Tee's inputs
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(ma, mb, m, True)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tee)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def teeT(m: _M, ma: _M, mb: _M) -> _M:  #51 (line in Coconut source)
    """
    teeT :: Monad m => TeeT m a b c -> MachineT m k a -> MachineT m k b -> MachineT m k c
    -- a machine from a Tee and two others that ask for the same sort of thing
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(ma, mb, m, False)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(teeT)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _joined(ma: _M, mb: _M, m: _M, sides: bool) -> _M:  #59 (line in Coconut source)
    """A Tee's machine, that asks for what its inputs do, or if sides, for its own inputs."""  #60 (line in Coconut source)
    _coconut_case_match_to_0 = force(m)  #61 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #62 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #62 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #62 (line in Coconut source)
        x = _coconut_sentinel  #62 (line in Coconut source)
        rest = _coconut_sentinel  #62 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #62 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #62 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #62 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #62 (line in Coconut source)
            _coconut_case_match_check_0 = True  #62 (line in Coconut source)
    if _coconut_case_match_check_0:  #62 (line in Coconut source)
        x = _coconut_match_set_name_x  #62 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: _joined(ma, mb, rest, sides)))  #63 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #64 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #64 (line in Coconut source)
            action = _coconut_sentinel  #64 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #64 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #64 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_1[0]  #64 (line in Coconut source)
                _coconut_case_match_check_0 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_0:  #64 (line in Coconut source)
            action = _coconut_match_set_name_action  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(_joined, {0: ma, 1: mb, 3: sides}, 4, ()))  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_sentinel  #66 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #66 (line in Coconut source)
            _coconut_match_set_name_side = _coconut_sentinel  #66 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #66 (line in Coconut source)
            waiting = _coconut_sentinel  #66 (line in Coconut source)
            func = _coconut_sentinel  #66 (line in Coconut source)
            side = _coconut_sentinel  #66 (line in Coconut source)
            otherwise = _coconut_sentinel  #66 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await):  #66 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_case_match_to_0  #66 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #66 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #66 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2[0]  #66 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_temp_2[1]  #66 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_2[2]  #66 (line in Coconut source)
                _coconut_case_match_check_0 = True  #66 (line in Coconut source)
        if _coconut_case_match_check_0:  #66 (line in Coconut source)
            waiting = _coconut_match_set_name_waiting  #66 (line in Coconut source)
            func = _coconut_match_set_name_func  #66 (line in Coconut source)
            side = _coconut_match_set_name_side  #66 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #66 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
            on_left = side == L  #67 (line in Coconut source)
            again = (lambda new: _joined(new, mb, waiting, sides)) if on_left else (lambda new: _joined(ma, new, waiting, sides))  #68 (line in Coconut source)
            _coconut_case_match_to_1 = force(ma if on_left else mb)  #69 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #70 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #70 (line in Coconut source)
                y = _coconut_sentinel  #70 (line in Coconut source)
                more = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Yield):  #70 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #70 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[0]  #70 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_3[1]  #70 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_case_match_check_1:  #70 (line in Coconut source)
                y = _coconut_match_set_name_y  #70 (line in Coconut source)
                more = _coconut_match_set_name_more  #70 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #70 (line in Coconut source)
                return _coconut_tail_call_of(_joined)(more if on_left else ma, mb if on_left else more, func(y), sides)  #71 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #72 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_sentinel  #72 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_sentinel  #72 (line in Coconut source)
                    _coconut_match_set_name_or_else = _coconut_sentinel  #72 (line in Coconut source)
                    use = _coconut_sentinel  #72 (line in Coconut source)
                    request = _coconut_sentinel  #72 (line in Coconut source)
                    or_else = _coconut_sentinel  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Await):  #72 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_4[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_request = _coconut_match_temp_4[1]  #72 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_4[2]  #72 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #72 (line in Coconut source)
                if _coconut_case_match_check_1:  #72 (line in Coconut source)
                    use = _coconut_match_set_name_use  #72 (line in Coconut source)
                    request = _coconut_match_set_name_request  #72 (line in Coconut source)
                    or_else = _coconut_match_set_name_or_else  #72 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #72 (line in Coconut source)
                    return _coconut_tail_call_of(Await)(lambda x: again(use(x)), side if sides else request, Later(lambda: again(or_else)))  #73 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #74 (line in Coconut source)
                    _coconut_match_set_name_input_action = _coconut_sentinel  #74 (line in Coconut source)
                    input_action = _coconut_sentinel  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Acting):  #74 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_input_action = _coconut_match_temp_5[0]  #74 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #74 (line in Coconut source)
                if _coconut_case_match_check_1:  #74 (line in Coconut source)
                    input_action = _coconut_match_set_name_input_action  #74 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #74 (line in Coconut source)
                    return _coconut_tail_call_of(acting)(input_action, again)  #75 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #76 (line in Coconut source)
                return _coconut_tail_call_of(_joined)(stopped if on_left else ma, mb if on_left else stopped, otherwise, sides)  #77 (line in Coconut source)
        else:  #78 (line in Coconut source)
            return stopped  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #59 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def addL(p: _M, m: _M) -> _M:  #82 (line in Coconut source)
    """
    addL :: Monad m => ProcessT m a b -> TeeT m b c d -> TeeT m a c d
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(tee)(p, echo, m)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addL)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def addR(p: _M, m: _M) -> _M:  #89 (line in Coconut source)
    """
    addR :: Monad m => ProcessT m b c -> TeeT m a c d -> TeeT m a b d
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(tee)(echo, p, m)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addR)  #89 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def capL(s: MachineT[T.Any, _coconut_typevar_A_3], m: MachineT[T_[_coconut_typevar_A_3, _coconut_typevar_B_3], _coconut_typevar_C_2]) -> MachineT[Is[_coconut_typevar_B_3], _coconut_typevar_C_2]:  #96 (line in Coconut source)
    """
    capL :: Monad m => SourceT m a -> TeeT m a b c -> ProcessT m b c
    -- a process, from a Tee whose left inputs come from a source
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(fit)(const(Refl), addL(s, m))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capL)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def capR(s: MachineT[T.Any, _coconut_typevar_B_4], m: MachineT[T_[_coconut_typevar_A_4, _coconut_typevar_B_4], _coconut_typevar_C_3]) -> MachineT[Is[_coconut_typevar_A_4], _coconut_typevar_C_3]:  #104 (line in Coconut source)
    """
    capR :: Monad m => SourceT m b -> TeeT m a b c -> ProcessT m a c
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(fit)(const(Refl), addR(s, m))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capR)  #104 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def capT(  #111 (line in Coconut source)
    left: MachineT[T.Any, _coconut_typevar_A_5], right: MachineT[T.Any, _coconut_typevar_B_5], m: MachineT[T_[_coconut_typevar_A_5, _coconut_typevar_B_5], _coconut_typevar_C_4]  #112 (line in Coconut source)
    ) -> MachineT[T.Any, _coconut_typevar_C_4]:  #113 (line in Coconut source)
    """
    capT :: Monad m => SourceT m a -> SourceT m b -> TeeT m a b c -> SourceT m c
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(plug)(tee(left, right, m))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capT)  #111 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def zipWithT(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_6], _coconut_typevar_C_5]) -> PlanT[T_[_coconut_typevar_A_6, _coconut_typevar_B_6], _coconut_typevar_C_5, Unit]:  #120 (line in Coconut source)
    """
    zipWithT :: (a -> b -> c) -> PlanT (T a b) c m ()
    -- the plan to do func once
    """  #124 (line in Coconut source)
    @do  #126 (line in Coconut source)
    async def _coconut_where_go_0() -> PlanT[T_[_coconut_typevar_A_6, _coconut_typevar_B_6], _coconut_typevar_C_5, Unit]:  #127 (line in Coconut source)
        x = await awaits(L)  #128 (line in Coconut source)
        y = await awaits(R)  #129 (line in Coconut source)
        return yield_(func(x, y))  #130 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"PlanT": lambda: PlanT, "T_": lambda: T_, "_coconut_typevar_A_6": lambda: _coconut_typevar_A_6, "_coconut_typevar_B_6": lambda: _coconut_typevar_B_6, "_coconut_typevar_C_5": lambda: _coconut_typevar_C_5, "Unit": lambda: Unit})  #126 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)()  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithT)  #120 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_7], _coconut_typevar_C_6]) -> MachineT[T_[_coconut_typevar_A_7, _coconut_typevar_B_7], _coconut_typevar_C_6]:  #133 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> Tee a b c
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(repeatedly)(zipWithT(func))  #137 (line in Coconut source)


#: zipping :: Tee a b (a, b)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #133 (line in Coconut source)


zipping: MachineT[T_[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])] = zipWith(lambda x, y: (x, y))  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "T_",  #145 (line in Coconut source)
    "L",  #146 (line in Coconut source)
    "R",  #147 (line in Coconut source)
    "tee",  #148 (line in Coconut source)
    "teeT",  #149 (line in Coconut source)
    "addL",  #150 (line in Coconut source)
    "addR",  #151 (line in Coconut source)
    "capL",  #152 (line in Coconut source)
    "capR",  #153 (line in Coconut source)
    "capT",  #154 (line in Coconut source)
    "zipWithT",  #155 (line in Coconut source)
    "zipWith",  #156 (line in Coconut source)
    "zipping",  #157 (line in Coconut source)
    "Tee",  #158 (line in Coconut source)
    "TeeT",  #159 (line in Coconut source)
    "Left_",  #160 (line in Coconut source)
    "Right_"]  #161 (line in Coconut source)
