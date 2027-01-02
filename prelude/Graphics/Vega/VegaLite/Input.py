#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3df76fbb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Graphics/Vega/VegaLite/Input.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Graphics.Vega.VegaLite.Input: where data comes from."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.Data.Aeson import Array  #5 (line in Coconut source)
from prelude.Data.Aeson import Null  #5 (line in Coconut source)
from prelude.Data.Aeson import Value  #5 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #5 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Specification import Property  #6 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Specification import VLData  #6 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Specification import VLDatasets  #6 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Specification import VLProperty  #6 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Specification import newer  #6 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Specification import properties  #6 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Foundation import FieldName  #9 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Data import DataValue  #10 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Data import DataValues  #10 (line in Coconut source)

from prelude.Data.Aeson import Object as _Object  #12 (line in Coconut source)

__all__ = []  #14 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    DataColumn = _coconut.TypeAliasType("DataColumn", '_coconut.typing.Sequence[(_coconut.typing.Tuple[FieldName, Value])]')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    DataColumn = _coconut_type_alias('DataColumn', '_coconut.typing.Sequence[(_coconut.typing.Tuple[FieldName, Value])]', _coconut.globals())  #16 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    DataRow = _coconut.TypeAliasType("DataRow", 'Value')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    DataRow = _coconut_type_alias('DataRow', 'Value', _coconut.globals())  #18 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    Data = _coconut.TypeAliasType("Data", '(_coconut.typing.Tuple[VLProperty, Value])')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Data = _coconut_type_alias('Data', '(_coconut.typing.Tuple[VLProperty, Value])', _coconut.globals())  #20 (line in Coconut source)



class _coconut_union_DataType(_coconut.union_base):  #23 (line in Coconut source)
    """
    What type a field of a file has. Dates have formats such as "%d %b %Y", or "" for
    the usual ones.
    """  #27 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FoNumber], _coconut.typing.Type[FoBoolean], _coconut.typing.Type[FoDate], _coconut.typing.Type[FoUtc]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataType]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('FoNumber', 'FoBoolean', 'FoDate', 'FoUtc')  #23 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #33 (line in Coconut source)
    def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
        if TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #33 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            if _coconut_match_args_len == 1:  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #34 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FoNumber):  #34 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FoNumber and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, FoNumber, 'FoNumber', 0)  #34 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)("number")  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
            if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, FoBoolean):  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FoBoolean and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, FoBoolean, 'FoBoolean', 0)  #35 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)("boolean")  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                _coconut_match_set_name_form = _coconut.unmatched  #36 (line in Coconut source)
                form = _coconut.unmatched  #36 (line in Coconut source)
            if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, FoDate):  #36 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is FoDate and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, FoDate, 'FoDate', 1)  #36 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_5[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                form = _coconut_match_set_name_form  #36 (line in Coconut source)

                return _coconut_tail_call_of(_dated)("date", form)  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                _coconut_match_set_name_form = _coconut.unmatched  #37 (line in Coconut source)
                form = _coconut.unmatched  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, FoUtc):  #37 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is FoUtc and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, FoUtc, 'FoUtc', 1)  #37 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_7[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                form = _coconut_match_set_name_form  #37 (line in Coconut source)

                return _coconut_tail_call_of(_dated)("utc", form)  #37 (line in Coconut source)



        if _coconut_match_check_0 is False:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DataType = _coconut.class_named(_coconut_py_str('DataType'))(_coconut_union_DataType)  #23 (line in Coconut source)
class FoNumber(_coconut_union_DataType, _coconut.collections.namedtuple("FoNumber", ()), _coconut.union_variant):  #28 (line in Coconut source)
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

class FoBoolean(_coconut_union_DataType, _coconut.collections.namedtuple("FoBoolean", ()), _coconut.union_variant):  #29 (line in Coconut source)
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

class FoDate(_coconut_union_DataType, _coconut.NamedTuple("FoDate", [("x", 'str')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('x',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        x: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #30 (line in Coconut source)
class FoUtc(_coconut_union_DataType, _coconut.NamedTuple("FoUtc", [("x", 'str')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('x',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        x: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #31 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    DataType: _coconut.typing.TypeAlias = FoNumber | FoBoolean | FoDate | FoUtc  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_DataType.__union_variants__ = (FoNumber, FoBoolean, FoDate, FoUtc)  #23 (line in Coconut source)
    _coconut_union_DataType.__union__ = _coconut_union_DataType  #23 (line in Coconut source)
    DataType = _coconut_union_DataType  #23 (line in Coconut source)

@_coconut_tco  #40 (line in Coconut source)
def _dated(kind: str, form: str) -> Value:  #40 (line in Coconut source)
    return _coconut_tail_call_of(toJSON)(f"{kind}:'{form}'" if form else kind)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dated)  #40 (line in Coconut source)


class _coconut_union_AnyFormat(_coconut.union_base, Property):  #43 (line in Coconut source)
    """What format data is in. Parse says which types the fields have."""  #44 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JSON], _coconut.typing.Type[CSV], _coconut.typing.Type[TSV], _coconut.typing.Type[DSV], _coconut.typing.Type[TopojsonFeature], _coconut.typing.Type[TopojsonMesh], _coconut.typing.Type[Parse]], ...]]'  #43 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyFormat]]'  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        _coconut_union_variants = ('JSON', 'CSV', 'TSV', 'DSV', 'TopojsonFeature', 'TopojsonMesh', 'Parse')  #43 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #53 (line in Coconut source)
    def __pairs__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #53 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        if not _coconut_match_check_1:  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #54 (line in Coconut source)
                path = _coconut.unmatched  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, JSON):  #54 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, JSON, 'JSON', 1)  #54 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_9[0]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                path = _coconut_match_set_name_path  #54 (line in Coconut source)

                return [("type", "json"), *([("property", path),] if path.strip() else [])]  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, CSV):  #57 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, CSV, 'CSV', 0)  #57 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)

                return [("type", "csv"),]  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TSV):  #58 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, TSV, 'TSV', 0)  #58 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_match_check_1:  #58 (line in Coconut source)

                return [("type", "tsv"),]  #58 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                _coconut_match_set_name_delimiter = _coconut.unmatched  #59 (line in Coconut source)
                delimiter = _coconut.unmatched  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DSV):  #59 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, DSV, 'DSV', 1)  #59 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_delimiter = _coconut_match_temp_15[0]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                delimiter = _coconut_match_set_name_delimiter  #59 (line in Coconut source)

                return [("type", "dsv"), ("delimiter", delimiter)]  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #60 (line in Coconut source)
                name = _coconut.unmatched  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, TopojsonFeature):  #60 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, TopojsonFeature, 'TopojsonFeature', 1)  #60 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_17[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                name = _coconut_match_set_name_name  #60 (line in Coconut source)

                return [("type", "topojson"), ("feature", name)]  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #61 (line in Coconut source)
                name = _coconut.unmatched  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, TopojsonMesh):  #61 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, TopojsonMesh, 'TopojsonMesh', 1)  #61 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_19[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                name = _coconut_match_set_name_name  #61 (line in Coconut source)

                return [("type", "topojson"), ("mesh", name)]  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                _coconut_match_set_name_types = _coconut.unmatched  #62 (line in Coconut source)
                types = _coconut.unmatched  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Parse):  #62 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, Parse, 'Parse', 1)  #62 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_21[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                types = _coconut_match_set_name_types  #62 (line in Coconut source)

                return [("parse", frozendict(types)),]  #62 (line in Coconut source)



        if _coconut_match_check_1 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def __pairs__', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyFormat = _coconut.class_named(_coconut_py_str('AnyFormat'))(_coconut_union_AnyFormat)  #43 (line in Coconut source)
class JSON(_coconut_union_AnyFormat, _coconut.NamedTuple("JSON", [("x", 'str')]), _coconut.union_variant, Property):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('x',)  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        x: str  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #45 (line in Coconut source)
        __iter_getitem__ = None  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #45 (line in Coconut source)
class CSV(_coconut_union_AnyFormat, _coconut.collections.namedtuple("CSV", ()), _coconut.union_variant, Property):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #46 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #46 (line in Coconut source)
        __iter_getitem__ = None  #46 (line in Coconut source)

class TSV(_coconut_union_AnyFormat, _coconut.collections.namedtuple("TSV", ()), _coconut.union_variant, Property):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #47 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #47 (line in Coconut source)
        __iter_getitem__ = None  #47 (line in Coconut source)

class DSV(_coconut_union_AnyFormat, _coconut.NamedTuple("DSV", [("x", 'str')]), _coconut.union_variant, Property):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('x',)  #48 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        x: str  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #48 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #48 (line in Coconut source)
        __iter_getitem__ = None  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #48 (line in Coconut source)
class TopojsonFeature(_coconut_union_AnyFormat, _coconut.NamedTuple("TopojsonFeature", [("x", 'str')]), _coconut.union_variant, Property):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('x',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        x: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #49 (line in Coconut source)
class TopojsonMesh(_coconut_union_AnyFormat, _coconut.NamedTuple("TopojsonMesh", [("x", 'str')]), _coconut.union_variant, Property):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('x',)  #50 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        x: str  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #50 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #50 (line in Coconut source)
        __iter_getitem__ = None  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #50 (line in Coconut source)
class Parse(_coconut_union_AnyFormat, _coconut.NamedTuple("Parse", [("x", '_coconut.typing.Sequence[(_coconut.typing.Tuple[FieldName, DataType])]')]), _coconut.union_variant, Property):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('x',)  #51 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        x: _coconut.typing.Sequence[(_coconut.typing.Tuple[FieldName, DataType])]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #51 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #51 (line in Coconut source)
        __iter_getitem__ = None  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #51 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    AnyFormat: _coconut.typing.TypeAlias = JSON | CSV | TSV | DSV | TopojsonFeature | TopojsonMesh | Parse  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _coconut_union_AnyFormat.__union_variants__ = (JSON, CSV, TSV, DSV, TopojsonFeature, TopojsonMesh, Parse)  #43 (line in Coconut source)
    _coconut_union_AnyFormat.__union__ = _coconut_union_AnyFormat  #43 (line in Coconut source)
    AnyFormat = _coconut_union_AnyFormat  #43 (line in Coconut source)

def _data(name: str, value: T.Any, formats: _coconut.typing.Sequence[AnyFormat]) -> Data:  #65 (line in Coconut source)
    return (VLData(), toJSON(frozendict(  #66 (line in Coconut source)
        [(name, value), *([("format", properties(formats)),] if formats else [])])))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data)  #65 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def dataFromUrl(url: str, formats: _coconut.typing.Sequence[AnyFormat]=()) -> Data:  #71 (line in Coconut source)
    """
    dataFromUrl :: Text -> [Format] -> Data
    -- data from a file, somewhere on the web, or next to the page
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_data)("url", url, formats)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFromUrl)  #71 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def dataFromSource(name: str, formats: _coconut.typing.Sequence[AnyFormat]=()) -> Data:  #79 (line in Coconut source)
    """
    dataFromSource :: Text -> [Format] -> Data
    -- data with a name, from datasets or from whatever shows the visualization
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(_data)("name", name, formats)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFromSource)  #79 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def dataFromJson(values: Value, formats: _coconut.typing.Sequence[AnyFormat]=()) -> Data:  #87 (line in Coconut source)
    """
    dataFromJson :: VLSpec -> [Format] -> Data
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_data)("values", values, formats)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFromJson)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def dataFromRows(formats: _coconut.typing.Sequence[AnyFormat], rows: _coconut.typing.Sequence[DataRow]) -> Data:  #94 (line in Coconut source)
    """
    dataFromRows :: [Format] -> [DataRow] -> Data
    -- data that's given one row at a time

        dataFromRows([], [
            *dataRow([("Animal", Str("Fish")), ("Age", Number(28))]),
            *dataRow([("Animal", Str("Dog")), ("Age", Number(12))]),
        ])
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_data)("values", rows, formats)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFromRows)  #94 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def dataRow(row: _coconut.typing.Sequence[(_coconut.typing.Tuple[FieldName, DataValue])], rows: _coconut.typing.Sequence[DataRow]=()) -> T.List[DataRow]:  #107 (line in Coconut source)
    """
    dataRow :: [(FieldName, DataValue)] -> [DataRow] -> [DataRow]
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(newer)(toJSON(frozendict(row)), rows)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataRow)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def dataFromColumns(formats: _coconut.typing.Sequence[AnyFormat], columns: _coconut.typing.Sequence[DataColumn]) -> Data:  #114 (line in Coconut source)
    """
    dataFromColumns :: [Format] -> [DataColumn] -> Data
    -- data that's given one column at a time

        dataFromColumns([], [
            *dataColumn("Animal", Strings(["Fish", "Dog", "Cat"])),
            *dataColumn("Age", Numbers([28, 12, 6])),
        ])
    """  #123 (line in Coconut source)
    # (a column that's shorter than others has nothing in the last rows)
    return _coconut_tail_call_of(_data)("values", [  #125 (line in Coconut source)
        frozendict((cell for cell in row if cell is not None))  #126 (line in Coconut source)
        for row in zip_longest(*columns)]  #127 (line in Coconut source)
        , formats)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFromColumns)  #114 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def dataColumn(  #131 (line in Coconut source)
    name: FieldName,  #132 (line in Coconut source)
    values: DataValues,  #133 (line in Coconut source)
    columns: _coconut.typing.Sequence[DataColumn]=()  #134 (line in Coconut source)
    ) -> T.List[DataColumn]:  #135 (line in Coconut source)
    """
    dataColumn :: FieldName -> DataValues -> [DataColumn] -> [DataColumn]
    """  #138 (line in Coconut source)
    column = [(name, x) for x in T.cast(Array, toJSON(values)).elems]  #139 (line in Coconut source)
    return _coconut_tail_call_of(newer)(column, columns)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataColumn)  #131 (line in Coconut source)


def datasets(named: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Data])]) -> Data:  #143 (line in Coconut source)
    """
    datasets :: [(Text, Data)] -> Data
    -- several sources of data, for dataFromSource
    """  #147 (line in Coconut source)
    return (VLDatasets(), toJSON(frozendict([(name, _only(data)) for name, data in named])))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(datasets)  #143 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    def _only(data: Data) -> Value:  #151 (line in Coconut source)
        """What a source of data has, without the name of its kind."""  #151 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #151 (line in Coconut source)
            if _coconut.isinstance(data, _coconut.tuple) and _coconut.len(data) == 2:  #151 (line in Coconut source)
                pass  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(data, data if not _coconut.isinstance(data, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #151 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, _Object, '_Object', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((data,)))  #154 (line in Coconut source)
        _coconut_case_item_0 = data  #154 (line in Coconut source)
        if _coconut.bool():  #154 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #154 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #154 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #154 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Object)  #154 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(_Object)(_coconut_case_item_1))[0]  #154 (line in Coconut source)
            if len(fields) == 1:  #154 (line in Coconut source)
                return next(iter(fields.values()))  #154 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((data,)))  #155 (line in Coconut source)
        if _coconut.isinstance(data, _coconut.abc.Sequence) and not _coconut.isinstance(data, (_coconut.str, _coconut.bytes)) and _coconut.len(data) == 2:  #155 (line in Coconut source)
            spec = data[1]  # pyright: ignore[reportGeneralTypeIssues]  #155 (line in Coconut source)
            return spec  #155 (line in Coconut source)


        raise _coconut.NotImplementedError  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    @_coconut_match_params('1 data', {"data": 'Data', "return": 'Value'})  #151 (line in Coconut source)
    def _only(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """What a source of data has, without the name of its kind."""  #151 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_2:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #154 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2):  #154 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22[1]  #154 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _Object if TYPE_CHECKING or _coconut_type(_Object) is _coconut_type else _coconut_checkable(_Object)):  #154 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, _Object, '_Object', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #154 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_24[0]  #154 (line in Coconut source)
                            if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                _coconut_match_check_2 = True  #154 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #154 (line in Coconut source)
                            _coconut_match_check_2 = None  #154 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_23, _Object, '_Object', 1, ())  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #154 (line in Coconut source)
                if len(fields) == 1:  #154 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #154 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, _Object(fields)) if len(fields) == 1)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)

                    return next(iter(fields.values()))  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut_match_check_2 = False  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #155 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2):  #155 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_25[1]  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #155 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #155 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, spec))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)

                return spec  #155 (line in Coconut source)



        if not _coconut_match_check_2:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _only', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #151 (line in Coconut source)




def dataName(name: str, data: Data) -> Data:  #158 (line in Coconut source)
    """
    dataName :: Text -> Data -> Data
    -- gives data a name, so that it can be used (or changed) by it
    """  #162 (line in Coconut source)
    _coconut_case_match_to_0 = data[1]  #163 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #164 (line in Coconut source)
    if TYPE_CHECKING:  #164 (line in Coconut source)
        _coconut_match_set_name_fields = _coconut.unmatched  #164 (line in Coconut source)
        fields = _coconut.unmatched  #164 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _Object if TYPE_CHECKING or _coconut_type(_Object) is _coconut_type else _coconut_checkable(_Object)):  #164 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_0, _Object, '_Object', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #164 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_26[0]  #164 (line in Coconut source)
            _coconut_case_match_check_0 = True  #164 (line in Coconut source)
    if _coconut_case_match_check_0:  #164 (line in Coconut source)
        fields = _coconut_match_set_name_fields  #164 (line in Coconut source)
    if _coconut_case_match_check_0 and not (len(fields) == 1):  #164 (line in Coconut source)
        _coconut_case_match_check_0 = False  #164 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            assert len(fields) == 1  #164 (line in Coconut source)
        return (VLData(), toJSON(_coconut_frozendict({"name": name, **fields})))  #165 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
        return data  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataName)  #158 (line in Coconut source)


noData: Data = (VLData(), Null())  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)
"""No data, rather than what's outside of a view."""  #171 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def dataSequence(start: float, stop: float, step: float) -> Data:  #174 (line in Coconut source)
    """
    dataSequence :: Double -> Double -> Double -> Data
    -- the numbers from start up to (and without) stop, in a field called "data"
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(_coconut_frozendict({"start": start, "stop": stop, "step": step}))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataSequence)  #174 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def dataSequenceAs(start: float, stop: float, step: float, name: FieldName) -> Data:  #182 (line in Coconut source)
    """
    dataSequenceAs :: Double -> Double -> Double -> FieldName -> Data
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(_coconut_frozendict({"start": start, "stop": stop, "step": step, "as": name}))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataSequenceAs)  #182 (line in Coconut source)


def _sequence(numbers: T.Mapping[str, T.Any]) -> Data:  #189 (line in Coconut source)
    return (VLData(), toJSON(_coconut_frozendict({"sequence": numbers})))  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #189 (line in Coconut source)
