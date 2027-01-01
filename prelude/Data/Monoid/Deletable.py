#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x38270c36

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Monoid/Deletable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Deletable (the monoid-extras package): a monoid with brackets
that delete whatever is between them.

    parts = (toDeletable("a"), deleteL, toDeletable("b"), deleteR, toDeletable("c"))
    unDelete(mconcat(parts)) == "ac"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Foldable  #12 (line in Coconut source)
from prelude.base.deriving import Functor  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.deriving import Traversable  #12 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_Deletable(_coconut.typing.Tuple['int', '_coconut_typevar_M_0', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0]):  #16 (line in Coconut source)
        __match_args__ = ('rights', 'value', 'lefts')  #16 (line in Coconut source)
        def __new__(cls, rights: 'int', value: '_coconut_typevar_M_0', lefts: 'int'):  #16 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def rights(self) -> 'int':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def value(self) -> '_coconut_typevar_M_0':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def lefts(self) -> 'int':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_Deletable(_coconut.NamedTuple("Deletable", [("rights", 'int'), ("value", '_coconut_typevar_M_0'), ("lefts", 'int')]), _coconut.typing.Generic[_coconut_typevar_M_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
@deriving(Read, Functor, Foldable, Traversable)  #15 (line in Coconut source)
class Deletable(_coconut_data_fields_Deletable[_coconut_typevar_M_0], _coconut.typing.Generic[_coconut_typevar_M_0]):  #16 (line in Coconut source)
    """
    data Deletable m = Deletable Int m Int
    -- with how many right brackets before it have yet to find a left one, and
    --  how many left brackets after it, a right one
    """  #21 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('rights', 'value', 'lefts')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        rights: int  #16 (line in Coconut source)
        value: _coconut_typevar_M_0  #16 (line in Coconut source)
        lefts: int  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rights, value, lefts,) = _coconut.data_field_getters(3)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

    if TYPE_CHECKING:  #23 (line in Coconut source)
        @_coconut_tco  #23 (line in Coconut source)
        def __mappend__(self, other: Deletable[_coconut_typevar_M_0]) -> Deletable[_coconut_typevar_M_0]:  #23 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #23 (line in Coconut source)
                if _coconut.isinstance(self, _coconut.unhandled_data_type(Deletable, 3)[0] or Deletable):  #23 (line in Coconut source)
                    if _coconut.isinstance(other, _coconut.unhandled_data_type(Deletable, 3)[0] or Deletable):  #23 (line in Coconut source)
                        pass  #23 (line in Coconut source)
                    else:  #23 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #23 (line in Coconut source)
                else:  #23 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #23 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Deletable, 'Deletable', 3)  # type: _coconut_matched_fields  #25 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Deletable, 'Deletable', 3)  # type: _coconut_matched_fields  #30 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Deletable, 'Deletable', 3)  # type: _coconut_matched_fields  #35 (line in Coconut source)
            if _coconut.isinstance(self, Deletable) and _coconut.isinstance(other, Deletable):  #29 (line in Coconut source)
                _coconut_case_r1_0 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(self))[0]  #29 (line in Coconut source)
                _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(self))[1]  #29 (line in Coconut source)
                _coconut_case_l1_0 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(self))[2]  #29 (line in Coconut source)
                _coconut_case_r2_0 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(other))[0]  #29 (line in Coconut source)
                _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(other))[1]  #29 (line in Coconut source)
                _coconut_case_l2_0 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(other))[2]  #29 (line in Coconut source)
                if _coconut_case_l1_0 == _coconut_case_r2_0:  #29 (line in Coconut source)
                    return Deletable(_coconut_case_r1_0, mappend(_coconut_case_x_0, _coconut_case_y_0), _coconut_case_l2_0)  #29 (line in Coconut source)
            if _coconut.isinstance(self, Deletable) and _coconut.isinstance(other, Deletable):  #30 (line in Coconut source)
                _coconut_case_r1_1 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(self))[0]  #30 (line in Coconut source)
                _coconut_case_l1_1 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(self))[2]  #30 (line in Coconut source)
                _coconut_case_r2_1 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(other))[0]  #30 (line in Coconut source)
                _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(other))[1]  #30 (line in Coconut source)
                _coconut_case_l2_1 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(other))[2]  #30 (line in Coconut source)
                if _coconut_case_l1_1 < _coconut_case_r2_1:  #30 (line in Coconut source)
                    return Deletable(_coconut_case_r1_1 + _coconut_case_r2_1 - _coconut_case_l1_1, _coconut_case_y_1, _coconut_case_l2_1)  #30 (line in Coconut source)
            if _coconut.isinstance(self, Deletable) and _coconut.isinstance(other, Deletable):  #35 (line in Coconut source)
                _coconut_case_r1_2 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(self))[0]  #35 (line in Coconut source)
                _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(self))[1]  #35 (line in Coconut source)
                _coconut_case_l1_2 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(self))[2]  #35 (line in Coconut source)
                _coconut_case_r2_2 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(other))[0]  #35 (line in Coconut source)
                _coconut_case_l2_2 = _coconut.data_fields_tuple(_coconut.fields_of(Deletable)(other))[2]  #35 (line in Coconut source)
                return Deletable(_coconut_case_r1_2, _coconut_case_x_1, _coconut_case_l2_2 + _coconut_case_l1_2 - _coconut_case_r2_2)  #35 (line in Coconut source)

            raise _coconut.NotImplementedError  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        @_coconut_tco  #23 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Deletable[_coconut_typevar_M_0]', "return": 'Deletable[_coconut_typevar_M_0]'}, classdict=_coconut.locals())  #23 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #23 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #23 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #23 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
            if not TYPE_CHECKING:  #23 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #23 (line in Coconut source)
            if not _coconut_match_check_0:  #25 (line in Coconut source)
                if not TYPE_CHECKING:  #25 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0],  #25 (line in Coconut source)
                        Deletable if TYPE_CHECKING or  #26 (line in Coconut source)
                        _coconut_type(Deletable) is _coconut_type else  #27 (line in Coconut source)
                        _coconut_checkable(Deletable))) if _coconut_match_args_len == 2 else False  #29 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1],  #25 (line in Coconut source)
                        Deletable if TYPE_CHECKING or  #26 (line in Coconut source)
                        _coconut_type(Deletable) is _coconut_type else  #27 (line in Coconut source)
                        _coconut_checkable(Deletable))) if _coconut_case_fact_0 else False  #29 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #25 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #25 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #25 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[1]  #25 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, Deletable if TYPE_CHECKING or _coconut_type(Deletable) is _coconut_type else _coconut_checkable(Deletable)))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Deletable if TYPE_CHECKING or _coconut_type(Deletable) is _coconut_type else _coconut_checkable(Deletable)))):  #25 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, Deletable, 'Deletable', 3)  # type: _coconut_matched_fields  #25 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_3, Deletable, 'Deletable', 3)  # type: _coconut_matched_fields  #25 (line in Coconut source)
                            if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_1 is not None):  #25 (line in Coconut source)
                                _coconut_match_set_name_r1 = _coconut_match_temp_0[0]  #25 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #25 (line in Coconut source)
                                _coconut_match_set_name_l1 = _coconut_match_temp_0[2]  #25 (line in Coconut source)
                                _coconut_match_set_name_r2 = _coconut_match_temp_1[0]  #25 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_1[1]  #25 (line in Coconut source)
                                _coconut_match_set_name_l2 = _coconut_match_temp_1[2]  #25 (line in Coconut source)
                                if not _coconut_match_kwargs:  #25 (line in Coconut source)
                                    _coconut_match_check_0 = True  #25 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #25 (line in Coconut source)
                                _coconut_match_check_0 = None  #25 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, Deletable, 'Deletable', 3, ())  #25 (line in Coconut source)
                    if _coconut_match_check_0:  #25 (line in Coconut source)
                        r1 = _coconut_match_set_name_r1  #25 (line in Coconut source)
                        x = _coconut_match_set_name_x  #25 (line in Coconut source)
                        l1 = _coconut_match_set_name_l1  #25 (line in Coconut source)
                        r2 = _coconut_match_set_name_r2  #25 (line in Coconut source)
                        y = _coconut_match_set_name_y  #25 (line in Coconut source)
                        l2 = _coconut_match_set_name_l2  #25 (line in Coconut source)
                        if l1 == r2:  #28 (line in Coconut source)

                            return _coconut_tail_call_of(Deletable)(r1, mappend(x, y), l2)  #29 (line in Coconut source)
                        else:  #25 (line in Coconut source)
                            _coconut_match_check_0 = False  #25 (line in Coconut source)
                            if not TYPE_CHECKING:  #25 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0],  #25 (line in Coconut source)
                                    Deletable if TYPE_CHECKING or  #26 (line in Coconut source)
                                    _coconut_type(Deletable) is _coconut_type else  #27 (line in Coconut source)
                                    _coconut_checkable(Deletable))) if _coconut_match_args_len == 2 else False  #29 (line in Coconut source)
                                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1],  #25 (line in Coconut source)
                                    Deletable if TYPE_CHECKING or  #26 (line in Coconut source)
                                    _coconut_type(Deletable) is _coconut_type else  #27 (line in Coconut source)
                                    _coconut_checkable(Deletable))) if _coconut_case_fact_0 else False  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #30 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #30 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #30 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[1]  #30 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Deletable if TYPE_CHECKING or _coconut_type(Deletable) is _coconut_type else _coconut_checkable(Deletable)))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Deletable if TYPE_CHECKING or _coconut_type(Deletable) is _coconut_type else _coconut_checkable(Deletable)))):  #30 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Deletable, 'Deletable', 3) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #30 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Deletable, 'Deletable', 3) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_5 else _coconut_match_temp_5  # type: _coconut_matched_fields  #30 (line in Coconut source)
                            if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #30 (line in Coconut source)
                                _coconut_match_set_name_r1 = _coconut_match_temp_6[0]  #30 (line in Coconut source)
                                _coconut_match_set_name_l1 = _coconut_match_temp_6[2]  #30 (line in Coconut source)
                                _coconut_match_set_name_r2 = _coconut_match_temp_7[0]  #30 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_7[1]  #30 (line in Coconut source)
                                _coconut_match_set_name_l2 = _coconut_match_temp_7[2]  #30 (line in Coconut source)
                                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                    _coconut_match_check_0 = True  #30 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #30 (line in Coconut source)
                                _coconut_match_check_0 = None  #30 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_4, Deletable, 'Deletable', 3, ())  #30 (line in Coconut source)
                    if _coconut_match_check_0:  #30 (line in Coconut source)
                        r1 = _coconut_match_set_name_r1  #30 (line in Coconut source)
                        l1 = _coconut_match_set_name_l1  #30 (line in Coconut source)
                        r2 = _coconut_match_set_name_r2  #30 (line in Coconut source)
                        y = _coconut_match_set_name_y  #30 (line in Coconut source)
                        l2 = _coconut_match_set_name_l2  #30 (line in Coconut source)
                        if l1 < r2:  #33 (line in Coconut source)

                            return _coconut_tail_call_of(Deletable)(r1 + r2 - l1, y, l2)  #34 (line in Coconut source)
                        else:  #30 (line in Coconut source)
                            _coconut_match_check_0 = False  #30 (line in Coconut source)
                            if not TYPE_CHECKING:  #30 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0],  #30 (line in Coconut source)
                                    Deletable if TYPE_CHECKING or  #31 (line in Coconut source)
                                    _coconut_type(Deletable) is _coconut_type else  #32 (line in Coconut source)
                                    _coconut_checkable(Deletable))) if _coconut_match_args_len == 2 else False  #34 (line in Coconut source)
                                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1],  #30 (line in Coconut source)
                                    Deletable if TYPE_CHECKING or  #31 (line in Coconut source)
                                    _coconut_type(Deletable) is _coconut_type else  #32 (line in Coconut source)
                                    _coconut_checkable(Deletable))) if _coconut_case_fact_0 else False  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #35 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #35 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #35 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1]  #35 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Deletable if TYPE_CHECKING or _coconut_type(Deletable) is _coconut_type else _coconut_checkable(Deletable)))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Deletable if TYPE_CHECKING or _coconut_type(Deletable) is _coconut_type else _coconut_checkable(Deletable)))):  #35 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Deletable, 'Deletable', 3) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #35 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Deletable, 'Deletable', 3) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #35 (line in Coconut source)
                            if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #35 (line in Coconut source)
                                _coconut_match_set_name_r1 = _coconut_match_temp_10[0]  #35 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_10[1]  #35 (line in Coconut source)
                                _coconut_match_set_name_l1 = _coconut_match_temp_10[2]  #35 (line in Coconut source)
                                _coconut_match_set_name_r2 = _coconut_match_temp_11[0]  #35 (line in Coconut source)
                                _coconut_match_set_name_l2 = _coconut_match_temp_11[2]  #35 (line in Coconut source)
                                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                    _coconut_match_check_0 = True  #35 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #35 (line in Coconut source)
                                _coconut_match_check_0 = None  #35 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_8, Deletable, 'Deletable', 3, ())  #35 (line in Coconut source)
                    if _coconut_match_check_0:  #35 (line in Coconut source)
                        r1 = _coconut_match_set_name_r1  #35 (line in Coconut source)
                        x = _coconut_match_set_name_x  #35 (line in Coconut source)
                        l1 = _coconut_match_set_name_l1  #35 (line in Coconut source)
                        r2 = _coconut_match_set_name_r2  #35 (line in Coconut source)
                        l2 = _coconut_match_set_name_l2  #35 (line in Coconut source)

                        return _coconut_tail_call_of(Deletable)(r1, x, l2 + l1 - r2)  #35 (line in Coconut source)


            if not _coconut_match_check_0:  #23 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #23 (line in Coconut source)




    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __mempty__() -> Deletable[T.Any]:  #38 (line in Coconut source)
        return _coconut_tail_call_of(Deletable)(0, mempty, 0)  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rights', 'value', 'lefts'))  #38 (line in Coconut source)

_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def toDeletable(x: _coconut_typevar_M_1) -> Deletable[_coconut_typevar_M_1]:  #41 (line in Coconut source)
    """
    toDeletable :: m -> Deletable m
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(Deletable)(0, x, 0)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDeletable)  #41 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #48 (line in Coconut source)

def unDelete(x: Deletable[_coconut_typevar_M_2]) -> _coconut_typevar_M_2:  #48 (line in Coconut source)
    """
    unDelete :: Deletable m -> m
    """  #51 (line in Coconut source)
    return x.value  #52 (line in Coconut source)


#: deleteL, deleteR :: Monoid m => Deletable m
#: -- everything between them is deleted
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unDelete)  #48 (line in Coconut source)


deleteL: Deletable[T.Any] = Deletable(0, mempty, 1)  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
deleteR: Deletable[T.Any] = Deletable(1, mempty, 0)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


__all__ = ["Deletable", "toDeletable", "unDelete", "deleteL", "deleteR"]  #61 (line in Coconut source)
