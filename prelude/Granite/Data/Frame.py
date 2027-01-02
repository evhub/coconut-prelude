#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6453be8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Data/Frame.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Data.Frame: columns of data with names, which charts refer to them by.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.deriving import Read  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)


@deriving(Read)  #12 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Column'))  #13 (line in Coconut source)
class _coconut_union_Column(_coconut.union_base):  #13 (line in Coconut source)
    """
    data Column = ColNum [Double] | ColCat [Text] | ColTime [Int64] | ColBool [Bool]
    """  #16 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ColNum], _coconut.typing.Type[ColCat], _coconut.typing.Type[ColTime], _coconut.typing.Type[ColBool]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Column]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('ColNum', 'ColCat', 'ColTime', 'ColBool')  #13 (line in Coconut source)
class ColNum(_coconut_union_Column, _coconut.NamedTuple("ColNum", [("nums", '_coconut.typing.Sequence[float]')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('nums',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        nums: _coconut.typing.Sequence[float]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nums,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nums',))  #18 (line in Coconut source)
class ColCat(_coconut_union_Column, _coconut.NamedTuple("ColCat", [("cats", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('cats',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        cats: _coconut.typing.Sequence[str]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cats,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cats',))  #19 (line in Coconut source)
class ColTime(_coconut_union_Column, _coconut.NamedTuple("ColTime", [("times", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('times',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        times: _coconut.typing.Sequence[int]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (times,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('times',))  #20 (line in Coconut source)
class ColBool(_coconut_union_Column, _coconut.NamedTuple("ColBool", [("bools", '_coconut.typing.Sequence[bool]')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('bools',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        bools: _coconut.typing.Sequence[bool]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bools,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bools',))  #21 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    Column: _coconut.typing.TypeAlias = ColNum | ColCat | ColTime | ColBool  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_Column.__union_variants__ = (ColNum, ColCat, ColTime, ColBool)  #13 (line in Coconut source)
    _coconut_union_Column.__union__ = _coconut_union_Column  #13 (line in Coconut source)
    Column = _coconut_union_Column  #13 (line in Coconut source)

def columnLength(col: Column) -> int:  #24 (line in Coconut source)
    """
    columnLength :: Column -> Int
    """  #27 (line in Coconut source)
    return len(col[0])  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnLength)  #24 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def columnAsNum(col: Column) -> Maybe[_coconut.typing.Sequence[float]]:  #31 (line in Coconut source)
        """
    columnAsNum :: Column -> Maybe [Double]
    -- Nothing for categories
    """  #31 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #31 (line in Coconut source)
            if _coconut.isinstance(col, ColNum) or _coconut.isinstance(col, ColBool) or _coconut.isinstance(col, ColTime) or _coconut.isinstance(col, ColCat):  #31 (line in Coconut source)
                pass  #31 (line in Coconut source)
            else:  #31 (line in Coconut source)
                _coconut.match_must_be_total(col)  #31 (line in Coconut source)
        if _coconut.isinstance(col, ColNum):  #37 (line in Coconut source)
            _coconut_case_xs_0 = col.nums  #37 (line in Coconut source)
            return Just(_coconut_case_xs_0)  #37 (line in Coconut source)
        if _coconut.isinstance(col, ColBool):  #38 (line in Coconut source)
            _coconut_case_xs_1 = col.bools  #38 (line in Coconut source)
            return Just(  #38 (line in Coconut source)
                (tuple)(  #41 (line in Coconut source)
                (_coconut.map)(float, _coconut_case_xs_1)))  #40 (line in Coconut source)
        if _coconut.isinstance(col, ColTime):  #43 (line in Coconut source)
            _coconut_case_xs_2 = col.times  #43 (line in Coconut source)
            return Just(  #43 (line in Coconut source)
                (tuple)(  #46 (line in Coconut source)
                (_coconut.map)(float, _coconut_case_xs_2)))  #45 (line in Coconut source)
        if _coconut.isinstance(col, ColCat):  #48 (line in Coconut source)
            return nothing  #48 (line in Coconut source)


        raise _coconut.NotImplementedError  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    @_coconut_match_params('1 col', {"col": 'Column', "return": 'Maybe[_coconut.typing.Sequence[float]]'})  #31 (line in Coconut source)
    def columnAsNum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)
        """
    columnAsNum :: Column -> Maybe [Double]
    -- Nothing for categories
    """  #31 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ColNum):  #37 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ColNum, 'ColNum', 1)  #37 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_1[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #37 (line in Coconut source)

                return _coconut_tail_call_of(Just)(xs)  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ColBool):  #38 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, ColBool, 'ColBool', 1)  #38 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_3[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #38 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #38 (line in Coconut source)
                    (tuple)(  #41 (line in Coconut source)
                    (_coconut.map)(float, xs)))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ColTime):  #43 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, ColTime, 'ColTime', 1)  #43 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_5[0]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #43 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #43 (line in Coconut source)
                    (tuple)(  #46 (line in Coconut source)
                    (_coconut.map)(float, xs)))  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ColCat):  #48 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, ColCat, 'ColCat', 1)  #48 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)

                return nothing  #48 (line in Coconut source)



        if _coconut_match_check_0 is False:  #31 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def columnAsNum', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)




if TYPE_CHECKING:  #51 (line in Coconut source)
    def columnAsText(col: Column) -> _coconut.typing.Sequence[str]:  #51 (line in Coconut source)
        """
    columnAsText :: Column -> [Text]
    """  #51 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #51 (line in Coconut source)
            if _coconut.isinstance(col, ColCat) or _coconut.isinstance(col, ColNum) or _coconut.isinstance(col, ColTime) or _coconut.isinstance(col, ColBool):  #51 (line in Coconut source)
                pass  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(col)  #51 (line in Coconut source)
        if _coconut.isinstance(col, ColCat):  #56 (line in Coconut source)
            _coconut_case_xs_3 = col.cats  #56 (line in Coconut source)
            return _coconut_case_xs_3  #56 (line in Coconut source)
        if _coconut.isinstance(col, ColNum):  #57 (line in Coconut source)
            _coconut_case_xs_4 = col.nums  #57 (line in Coconut source)
            return tuple((show(float(x)) for x in _coconut_case_xs_4))  #57 (line in Coconut source)
        if _coconut.isinstance(col, ColTime):  #58 (line in Coconut source)
            _coconut_case_xs_5 = col.times  #61 (line in Coconut source)
            return ((tuple)(  #61 (line in Coconut source)
                (_coconut.map)(str, _coconut_case_xs_5)))  #60 (line in Coconut source)
        if _coconut.isinstance(col, ColBool):  #63 (line in Coconut source)
            _coconut_case_xs_6 = col.bools  #66 (line in Coconut source)
            return ((tuple)(  #66 (line in Coconut source)
                (_coconut.map)(str, _coconut_case_xs_6)))  #65 (line in Coconut source)


        raise _coconut.NotImplementedError  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    @_coconut_match_params('1 col', {"col": 'Column', "return": '_coconut.typing.Sequence[str]'})  #51 (line in Coconut source)
    def columnAsText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """
    columnAsText :: Column -> [Text]
    """  #51 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        if not _coconut_match_check_1:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ColCat):  #56 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, ColCat, 'ColCat', 1)  #56 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_9[0]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #56 (line in Coconut source)

                return xs  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ColNum):  #57 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, ColNum, 'ColNum', 1)  #57 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_11[0]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #57 (line in Coconut source)

                return tuple((show(float(x)) for x in xs))  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ColTime):  #58 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, ColTime, 'ColTime', 1)  #58 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_13[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_match_check_1:  #58 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #58 (line in Coconut source)

                return ((tuple)(  #61 (line in Coconut source)
                    (_coconut.map)(str, xs)))  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ColBool):  #63 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, ColBool, 'ColBool', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_15[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #63 (line in Coconut source)

                return ((tuple)(  #66 (line in Coconut source)
                    (_coconut.map)(str, xs)))  #65 (line in Coconut source)



        if _coconut_match_check_1 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def columnAsText', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




@deriving(Read)  #70 (line in Coconut source)
class DataFrame(_coconut.NamedTuple("DataFrame", [("unDataFrame", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Column])]')])):  #71 (line in Coconut source)
    """
    newtype DataFrame = DataFrame { unDataFrame :: [(Text, Column)] }
    """  #74 (line in Coconut source)


    #: emptyFrame :: DataFrame
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('unDataFrame',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        unDataFrame: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Column])]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unDataFrame,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unDataFrame',))  #71 (line in Coconut source)

emptyFrame = DataFrame(())  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def addColumn(name: str, col: Column, df: DataFrame) -> DataFrame:  #81 (line in Coconut source)
    """
    addColumn :: Text -> Column -> DataFrame -> DataFrame
    -- in the place of one that has the same name, or else at the end
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(DataFrame)(  #86 (line in Coconut source)
        tuple(((n, col if n == name else c) for n, c in df.unDataFrame))  #87 (line in Coconut source)
        if name in columnNames(df)  #88 (line in Coconut source)
        else (*df.unDataFrame, (name, col)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addColumn)  #81 (line in Coconut source)


def lookupColumn(name: str, df: DataFrame) -> Maybe[Column]:  #93 (line in Coconut source)
    """
    lookupColumn :: Text -> DataFrame -> Maybe Column
    """  #96 (line in Coconut source)
    return next((Just(c) for n, c in df.unDataFrame if n == name), nothing)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupColumn)  #93 (line in Coconut source)


def columnNames(df: DataFrame) -> T.List[str]:  #100 (line in Coconut source)
    """
    columnNames :: DataFrame -> [Text]
    """  #103 (line in Coconut source)
    return [name for name, _ in df.unDataFrame]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnNames)  #100 (line in Coconut source)


def frameLength(df: DataFrame) -> int:  #107 (line in Coconut source)
    """
    frameLength :: DataFrame -> Int
    """  #110 (line in Coconut source)
    return max((columnLength(c) for _, c in df.unDataFrame), default=0)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frameLength)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def fromColumns(columns: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Column])]) -> DataFrame:  #114 (line in Coconut source)
    """
    fromColumns :: [(Text, Column)] -> DataFrame
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(DataFrame)(tuple(columns))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromColumns)  #114 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #121 (line in Coconut source)

def pickRows(rows: _coconut.typing.Iterable[int], col: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #121 (line in Coconut source)
    """
    pickRows :: [Int] -> Column -> Column
    """  #124 (line in Coconut source)
    _coconut_where_xs_0 = T.cast(T.Any, col)[0]  #126 (line in Coconut source)


    return T.cast(T.Any, type(col))(tuple((_coconut_where_xs_0[i] for i in rows if i < len(_coconut_where_xs_0))))  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pickRows)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def filterByRows(rows: _coconut.typing.Sequence[int], df: DataFrame) -> DataFrame:  #129 (line in Coconut source)
    """
    filterByRows :: [Int] -> DataFrame -> DataFrame
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(DataFrame)(tuple(((n, pickRows(rows, c)) for n, c in df.unDataFrame)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterByRows)  #129 (line in Coconut source)


def uniqueText(xs: _coconut.typing.Iterable[str]) -> T.List[str]:  #136 (line in Coconut source)
    """
    uniqueText :: [Text] -> [Text]
    """  #139 (line in Coconut source)
    return list(dict.fromkeys(xs))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqueText)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def textOr(default: str, ref: Maybe[T.Any], df: DataFrame, size: int) -> _coconut.typing.Sequence[str]:  #143 (line in Coconut source)
    """What a column says, or the same for each row if there's no such column."""  #144 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #145 (line in Coconut source)
        (default,) * size,  #146 (line in Coconut source)
        columnAsText,  #147 (line in Coconut source)
        ref.__bind__(lambda r: lookupColumn(r.name, df)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textOr)  #143 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "addColumn",  #153 (line in Coconut source)
    "ColBool",  #154 (line in Coconut source)
    "ColCat",  #155 (line in Coconut source)
    "ColNum",  #156 (line in Coconut source)
    "ColTime",  #157 (line in Coconut source)
    "Column",  #158 (line in Coconut source)
    "columnAsNum",  #159 (line in Coconut source)
    "columnAsText",  #160 (line in Coconut source)
    "columnLength",  #161 (line in Coconut source)
    "columnNames",  #162 (line in Coconut source)
    "DataFrame",  #163 (line in Coconut source)
    "emptyFrame",  #164 (line in Coconut source)
    "filterByRows",  #165 (line in Coconut source)
    "frameLength",  #166 (line in Coconut source)
    "fromColumns",  #167 (line in Coconut source)
    "lookupColumn",  #168 (line in Coconut source)
    "pickRows",  #169 (line in Coconut source)
    "textOr",  #170 (line in Coconut source)
    "uniqueText"]  #171 (line in Coconut source)
