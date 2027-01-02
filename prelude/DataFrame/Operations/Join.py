#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x64984b51

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Operations/Join.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Operations.Join: rows of two data frames that have the same keys.

Other columns with the same name in both become a column of Theses.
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


if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import error  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import ensureNullable  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import gather  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import gatherMaybe  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import hashable  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import zipTheseColumns  #8 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #17 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import insertColumn  #17 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #18 (line in Coconut source)
from prelude.DataFrame.Operations.Core import missingColumns  #19 (line in Coconut source)
from prelude.DataFrame.Operations.Core import renameMany  #19 (line in Coconut source)


class _coconut_union_JoinType(_coconut.union_base):  #22 (line in Coconut source)
    """
    data JoinType = INNER | LEFT | RIGHT | FULL_OUTER
    """  #25 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[INNER], _coconut.typing.Type[LEFT], _coconut.typing.Type[RIGHT], _coconut.typing.Type[FULL_OUTER]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JoinType]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('INNER', 'LEFT', 'RIGHT', 'FULL_OUTER')  #22 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_JoinType = _coconut.class_named(_coconut_py_str('JoinType'))(_coconut_union_JoinType)  #22 (line in Coconut source)
class INNER(_coconut_union_JoinType, _coconut.collections.namedtuple("INNER", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class LEFT(_coconut_union_JoinType, _coconut.collections.namedtuple("LEFT", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class RIGHT(_coconut_union_JoinType, _coconut.collections.namedtuple("RIGHT", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class FULL_OUTER(_coconut_union_JoinType, _coconut.collections.namedtuple("FULL_OUTER", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)



if TYPE_CHECKING:  #22 (line in Coconut source)
    JoinType: _coconut.typing.TypeAlias = INNER | LEFT | RIGHT | FULL_OUTER  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_JoinType.__union_variants__ = (INNER, LEFT, RIGHT, FULL_OUTER)  #22 (line in Coconut source)
    _coconut_union_JoinType.__union__ = _coconut_union_JoinType  #22 (line in Coconut source)
    JoinType = _coconut_union_JoinType  #22 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def join(how: JoinType, keys: _coconut.typing.Sequence[str], left: DataFrame, right: DataFrame) -> DataFrame:  #32 (line in Coconut source)
        """
    join :: JoinType -> [Text] -> DataFrame -> DataFrame -> DataFrame
    """  #32 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #32 (line in Coconut source)
            if _coconut.isinstance(how, INNER) or _coconut.isinstance(how, LEFT) or _coconut.isinstance(how, RIGHT) or _coconut.isinstance(how, FULL_OUTER):  #32 (line in Coconut source)
                pass  #32 (line in Coconut source)
            else:  #32 (line in Coconut source)
                _coconut.match_must_be_total(how)  #32 (line in Coconut source)
        if _coconut.isinstance(how, INNER):  #37 (line in Coconut source)
            return innerJoin(keys, left, right)  #37 (line in Coconut source)
        if _coconut.isinstance(how, LEFT):  #38 (line in Coconut source)
            return leftJoin(keys, left, right)  #38 (line in Coconut source)
        if _coconut.isinstance(how, RIGHT):  #39 (line in Coconut source)
            return rightJoin(keys, left, right)  #39 (line in Coconut source)
        if _coconut.isinstance(how, FULL_OUTER):  #40 (line in Coconut source)
            return fullOuterJoin(keys, left, right)  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('1 how, keys, left, right', {"how": 'JoinType', "keys": '_coconut.typing.Sequence[str]', "left": 'DataFrame', "right": 'DataFrame', "return": 'DataFrame'})  #32 (line in Coconut source)
    def join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    join :: JoinType -> [Text] -> DataFrame -> DataFrame -> DataFrame
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("keys" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("right" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #37 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("keys")  #37 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #37 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("right")  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, INNER):  #37 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is INNER and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, INNER, 'INNER', 0)  #37 (line in Coconut source)
                    _coconut_match_set_name_keys = _coconut_match_temp_1  #37 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_2  #37 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_3  #37 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #37 (line in Coconut source)
                left = _coconut_match_set_name_left  #37 (line in Coconut source)
                right = _coconut_match_set_name_right  #37 (line in Coconut source)

                return _coconut_tail_call_of(innerJoin)(keys, left, right)  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("keys" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("right" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("keys")  #38 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #38 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("right")  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, LEFT):  #38 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is LEFT and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, LEFT, 'LEFT', 0)  #38 (line in Coconut source)
                    _coconut_match_set_name_keys = _coconut_match_temp_6  #38 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_7  #38 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_8  #38 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #38 (line in Coconut source)
                left = _coconut_match_set_name_left  #38 (line in Coconut source)
                right = _coconut_match_set_name_right  #38 (line in Coconut source)

                return _coconut_tail_call_of(leftJoin)(keys, left, right)  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("keys" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("right" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("keys")  #39 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #39 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("right")  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, RIGHT):  #39 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is RIGHT and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, RIGHT, 'RIGHT', 0)  #39 (line in Coconut source)
                    _coconut_match_set_name_keys = _coconut_match_temp_11  #39 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_12  #39 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_13  #39 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #39 (line in Coconut source)
                left = _coconut_match_set_name_left  #39 (line in Coconut source)
                right = _coconut_match_set_name_right  #39 (line in Coconut source)

                return _coconut_tail_call_of(rightJoin)(keys, left, right)  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("keys" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("right" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("keys")  #40 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #40 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("right")  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, FULL_OUTER):  #40 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is FULL_OUTER and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, FULL_OUTER, 'FULL_OUTER', 0)  #40 (line in Coconut source)
                    _coconut_match_set_name_keys = _coconut_match_temp_16  #40 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_17  #40 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_18  #40 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #40 (line in Coconut source)
                left = _coconut_match_set_name_left  #40 (line in Coconut source)
                right = _coconut_match_set_name_right  #40 (line in Coconut source)

                return _coconut_tail_call_of(fullOuterJoin)(keys, left, right)  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def join', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




@_coconut_tco  #43 (line in Coconut source)
def joinOn(  #43 (line in Coconut source)
    how: JoinType,  #44 (line in Coconut source)
    keys: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])],  #45 (line in Coconut source)
    left: DataFrame,  #46 (line in Coconut source)
    right: DataFrame  #47 (line in Coconut source)
    ) -> DataFrame:  #48 (line in Coconut source)
    """
    joinOn :: JoinType -> [(Text, Text)] -> DataFrame -> DataFrame -> DataFrame
    -- by keys with other names on the right, whose names in the result are the left's
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(join)(  #53 (line in Coconut source)
        how,  #54 (line in Coconut source)
        [a for a, _ in keys],  #55 (line in Coconut source)
        left,  #56 (line in Coconut source)
        renameMany([(b, a) for a, b in keys if a != b], right))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinOn)  #43 (line in Coconut source)


def _keys(names: _coconut.typing.Sequence[str], df: DataFrame) -> T.List[T.Any]:  #61 (line in Coconut source)
    """Each row's key."""  #62 (line in Coconut source)
    return list(zip(*[map(hashable, df.columns[name].values) for name in names]))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys)  #61 (line in Coconut source)


def _checked(name: str, keys: _coconut.typing.Sequence[str], left: DataFrame, right: DataFrame) -> None:  #66 (line in Coconut source)
    missingColumns(keys, name, left)  #67 (line in Coconut source)
    missingColumns(keys, name, right)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #66 (line in Coconut source)


def _places(keys: _coconut.typing.Sequence[str], right: DataFrame) -> T.Mapping[T.Any, _coconut.typing.Sequence[int]]:  #71 (line in Coconut source)
    """The rows that have each key."""  #72 (line in Coconut source)
    found = _keys(keys, right)  #73 (line in Coconut source)
    return collectby(_coconut_partial(_coconut.operator.getitem, found), range(right.size))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #71 (line in Coconut source)


def _pairs(  #77 (line in Coconut source)
    keys: _coconut.typing.Sequence[str],  #78 (line in Coconut source)
    left: DataFrame,  #79 (line in Coconut source)
    right: DataFrame,  #80 (line in Coconut source)
    outer: bool  #81 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[int, _coconut.typing.Optional[int]])]:  #82 (line in Coconut source)
    """Rows of the left and of the right that go together."""  #83 (line in Coconut source)
    places = _places(keys, right)  #84 (line in Coconut source)
    unmatched: _coconut.typing.Sequence[_coconut.typing.Optional[int]] = [None,] if outer else []  #85 (line in Coconut source)
    return [  #86 (line in Coconut source)
        (i, j)  #87 (line in Coconut source)
        for i, key in enumerate(_keys(keys, left))  #88 (line in Coconut source)
        for j in places.get(key, unmatched)]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #77 (line in Coconut source)


def _assembled(  #93 (line in Coconut source)
    keys: _coconut.typing.Sequence[str],  #94 (line in Coconut source)
    size: int,  #95 (line in Coconut source)
    left: T.Mapping[str, Column],  #96 (line in Coconut source)
    right: T.Mapping[str, Column]  #97 (line in Coconut source)
    ) -> DataFrame:  #98 (line in Coconut source)
    """The left's columns, and the right's that aren't keys."""  #99 (line in Coconut source)
    return reduce(  #100 (line in Coconut source)
        lambda df, named: insertColumn(  #101 (line in Coconut source)
            named[0],  #102 (line in Coconut source)
            zipTheseColumns(left[named[0]], named[1]) if named[0] in left else named[1],  #103 (line in Coconut source)
            df),  #104 (line in Coconut source)
        [(name, c) for name, c in right.items() if name not in keys],  #106 (line in Coconut source)
        DataFrame(frozendict(left), size))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assembled)  #93 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _gathered(  #111 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, Column], Column],  #112 (line in Coconut source)
    indices: T.Any,  #113 (line in Coconut source)
    df: DataFrame  #114 (line in Coconut source)
    ) -> T.Mapping[str, Column]:  #115 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)([(name, f(indices, c)) for name, c in df.columns.items()])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gathered)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def innerJoin(keys: _coconut.typing.Sequence[str], left: DataFrame, right: DataFrame) -> DataFrame:  #119 (line in Coconut source)
    """
    innerJoin :: [Text] -> DataFrame -> DataFrame -> DataFrame
    -- every pair of rows with the same keys
    """  #123 (line in Coconut source)
    _checked("innerJoin", keys, left, right)  #124 (line in Coconut source)
    pairs = _pairs(keys, left, right, False)  #125 (line in Coconut source)
    return _coconut_tail_call_of(_assembled)(  #126 (line in Coconut source)
        keys,  #127 (line in Coconut source)
        len(pairs),  #128 (line in Coconut source)
        _gathered(gather, [i for i, _ in pairs], left),  #129 (line in Coconut source)
        _gathered(gather, [j for _, j in pairs], right))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerJoin)  #119 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def leftJoin(keys: _coconut.typing.Sequence[str], left: DataFrame, right: DataFrame) -> DataFrame:  #134 (line in Coconut source)
    """
    leftJoin, rightJoin :: [Text] -> DataFrame -> DataFrame -> DataFrame
    -- also the rows of one side whose keys the other hasn't got
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_left_join)("leftJoin", keys, left, right)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftJoin)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _left_join(  #142 (line in Coconut source)
    name: str,  #143 (line in Coconut source)
    keys: _coconut.typing.Sequence[str],  #144 (line in Coconut source)
    left: DataFrame,  #145 (line in Coconut source)
    right: DataFrame  #146 (line in Coconut source)
    ) -> DataFrame:  #147 (line in Coconut source)
    if not left.size or not right.size:  #148 (line in Coconut source)
        return left  #149 (line in Coconut source)
    _checked(name, keys, left, right)  #150 (line in Coconut source)
    pairs = _pairs(keys, left, right, True)  #151 (line in Coconut source)
    return _coconut_tail_call_of(_assembled)(  #152 (line in Coconut source)
        keys,  #153 (line in Coconut source)
        len(pairs),  #154 (line in Coconut source)
        _gathered(gather, [i for i, _ in pairs], left),  #155 (line in Coconut source)
        _gathered(gatherMaybe, [j for _, j in pairs], right))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_left_join)  #142 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def rightJoin(keys: _coconut.typing.Sequence[str], left: DataFrame, right: DataFrame) -> DataFrame:  #160 (line in Coconut source)
    return _coconut_tail_call_of(_left_join)("rightJoin", keys, right, left)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightJoin)  #160 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def fullOuterJoin(keys: _coconut.typing.Sequence[str], left: DataFrame, right: DataFrame) -> DataFrame:  #164 (line in Coconut source)
    """
    fullOuterJoin :: [Text] -> DataFrame -> DataFrame -> DataFrame
    -- also the rows of both sides whose keys the other hasn't got
    """  #168 (line in Coconut source)
    if not right.size:  #169 (line in Coconut source)
        return left  #170 (line in Coconut source)
    if not left.size:  #171 (line in Coconut source)
        return right  #172 (line in Coconut source)
    _checked("fullOuterJoin", keys, left, right)  #173 (line in Coconut source)
    theirs = set(_keys(keys, left))  #174 (line in Coconut source)
    pairs = _pairs(keys, left, right, True) + [  #175 (line in Coconut source)
        (None, j) for j, key in enumerate(_keys(keys, right)) if key not in theirs]  #176 (line in Coconut source)
    ours = _gathered(gatherMaybe, [i for i, _ in pairs], left)  #178 (line in Coconut source)
    others = _gathered(gatherMaybe, [j for _, j in pairs], right)  #179 (line in Coconut source)
    return _coconut_tail_call_of(_assembled)(  #180 (line in Coconut source)
        keys,  #181 (line in Coconut source)
        len(pairs),  #182 (line in Coconut source)
        frozendict([  #183 (line in Coconut source)
            (name, _either_key(c, others[name]) if name in keys else c)  #184 (line in Coconut source)
            for name, c in ours.items()]),  #185 (line in Coconut source)
        others)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOuterJoin)  #164 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _either_key(a: Column, b: Column) -> Column:  #191 (line in Coconut source)
    """A key from whichever side has it."""  #192 (line in Coconut source)
    if baseType(a.tp) != baseType(b.tp):  #193 (line in Coconut source)
        return _coconut_tail_call_of(error)("Cannot join columns of different types")  #194 (line in Coconut source)
    found = [  #195 (line in Coconut source)
        x if (isinstance)(x, Just) else y  #196 (line in Coconut source)
        for x, y in zip(ensureNullable(a).values, ensureNullable(b).values)]  #197 (line in Coconut source)
    if nothing in found:  #200 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(found, ensureNullable(a).tp)  #200 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([x.x for x in found], baseType(a.tp))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_key)  #191 (line in Coconut source)


__all__ = [  #205 (line in Coconut source)
    "FULL_OUTER",  #206 (line in Coconut source)
    "fullOuterJoin",  #207 (line in Coconut source)
    "INNER",  #208 (line in Coconut source)
    "innerJoin",  #209 (line in Coconut source)
    "join",  #210 (line in Coconut source)
    "joinOn",  #211 (line in Coconut source)
    "JoinType",  #212 (line in Coconut source)
    "LEFT",  #213 (line in Coconut source)
    "leftJoin",  #214 (line in Coconut source)
    "RIGHT",  #215 (line in Coconut source)
    "rightJoin"]  #216 (line in Coconut source)
