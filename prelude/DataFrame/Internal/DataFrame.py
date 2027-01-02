#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x55129411

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Internal/DataFrame.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Internal.DataFrame: data frames, and how they're shown.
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


if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from prelude.base.show import show  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.Aeson import Value  #7 (line in Coconut source)
from prelude.Data.Aeson import encode  #7 (line in Coconut source)
from prelude.DataFrame.Display.Format import DefaultFloat  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import DefaultInt  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import Fixed  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import FloatFormat  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import Fraction  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import IntFormat  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import IntThousands  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import MixedFraction  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import Percent  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import Scientific  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import Significant  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import WithThousands  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import formatDouble  #8 (line in Coconut source)
from prelude.DataFrame.Display.Format import formatInteger  #8 (line in Coconut source)
from prelude.DataFrame.Display.Terminal.PrettyPrint import Markdown  #24 (line in Coconut source)
from prelude.DataFrame.Display.Terminal.PrettyPrint import Plain  #24 (line in Coconut source)
from prelude.DataFrame.Display.Terminal.PrettyPrint import RenderFormat  #24 (line in Coconut source)
from prelude.DataFrame.Display.Terminal.PrettyPrint import showTable  #24 (line in Coconut source)
from prelude.DataFrame.Errors import ColumnsNotFoundException  #30 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Column import appendColumns  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Column import columnLength  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Column import columnTypeString  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Column import expandColumn  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Column import leftExpandColumn  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Column import toColumn  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Column import zipTheseColumns  #31 (line in Coconut source)
from prelude.DataFrame.Internal.Types import Type  #42 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #42 (line in Coconut source)
from prelude.DataFrame.Internal.Types import isNullable  #42 (line in Coconut source)


class DataFrame(_coconut.NamedTuple("DataFrame", [("columns", 'T.Mapping[str, Column]'), ("size", 'int')])):  #45 (line in Coconut source)
    """
    data DataFrame
    -- columns of the same length, by their names and in order; they're equal
    --  with the same columns in any order. a <> b has the rows of both, and
    --  a ||| b the columns
    """  #51 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('columns', 'size')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        columns: T.Mapping[str, Column]  #45 (line in Coconut source)
        size: int  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns, size,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    @_coconut_tco  #53 (line in Coconut source)
    def __mappend__(self, other: DataFrame) -> DataFrame:  #53 (line in Coconut source)
        return _coconut_tail_call_of(_append_rows)(self, other)  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __mempty__() -> DataFrame:  #56 (line in Coconut source)
        return empty  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __show__(self) -> str:  #58 (line in Coconut source)
        return _coconut_tail_call_of(renderWith)(Plain(), defaultDisplayOptions, self)  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __str__(self) -> str:  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __repr__(self) -> str:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #62 (line in Coconut source)


    #: empty :: DataFrame

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns', 'size'))  #62 (line in Coconut source)

empty: DataFrame = DataFrame(_coconut_frozendict(), 0)  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


def _append_rows(a: DataFrame, b: DataFrame) -> DataFrame:  #69 (line in Coconut source)
    """The rows of both, with missing values where one doesn't have a column."""  #70 (line in Coconut source)
    return (  #71 (line in Coconut source)
        b if not a.columns  #72 (line in Coconut source)
        else a if not b.columns  #73 (line in Coconut source)
        else DataFrame(  #74 (line in Coconut source)
            frozendict({  #75 (line in Coconut source)
                name: _append_column(a, b, name)  #76 (line in Coconut source)
                for name in dict.fromkeys((*a.columns, *b.columns))}),  #77 (line in Coconut source)
            a.size + b.size))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append_rows)  #69 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def _append_column(a: DataFrame, b: DataFrame, name: str) -> Column:  #84 (line in Coconut source)

        if name not in b.columns:  #86 (line in Coconut source)
            return expandColumn(a.size + b.size, a.columns[name])  #87 (line in Coconut source)
        if name not in a.columns:  #88 (line in Coconut source)
            return leftExpandColumn(a.size + b.size, b.columns[name])  #89 (line in Coconut source)
        return appendColumns([a.columns[name], b.columns[name]])  #90 (line in Coconut source)




else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('0 a, b, name', {"a": 'DataFrame', "b": 'DataFrame', "name": 'str', "return": 'Column'})  #84 (line in Coconut source)
    def _append_column(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #86 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #86 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_0  #86 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1  #86 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                a = _coconut_match_set_name_a  #86 (line in Coconut source)
                b = _coconut_match_set_name_b  #86 (line in Coconut source)
                name = _coconut_match_set_name_name  #86 (line in Coconut source)
                if name not in b.columns:  #86 (line in Coconut source)

                    return _coconut_tail_call_of(expandColumn)(a.size + b.size, a.columns[name])  #87 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut_match_check_0 = False  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #88 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #88 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_3  #88 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_4  #88 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_5  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                a = _coconut_match_set_name_a  #88 (line in Coconut source)
                b = _coconut_match_set_name_b  #88 (line in Coconut source)
                name = _coconut_match_set_name_name  #88 (line in Coconut source)
                if name not in a.columns:  #88 (line in Coconut source)

                    return _coconut_tail_call_of(leftExpandColumn)(a.size + b.size, b.columns[name])  #89 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #90 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #90 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #90 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_6  #90 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_7  #90 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_8  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                a = _coconut_match_set_name_a  #90 (line in Coconut source)
                b = _coconut_match_set_name_b  #90 (line in Coconut source)
                name = _coconut_match_set_name_name  #90 (line in Coconut source)

                return _coconut_tail_call_of(appendColumns)([a.columns[name], b.columns[name]])  #90 (line in Coconut source)





        if _coconut_match_check_0 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _append_column', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




def _coconut_op_U7c_U7c_U7c(a: DataFrame, b: DataFrame) -> DataFrame:  #96 (line in Coconut source)
    """
    (|||) :: DataFrame -> DataFrame -> DataFrame
    -- the columns of both; ones with the same name are joined into Theses
    """  #100 (line in Coconut source)
    return reduce(_beside, b.columns.items(), a)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7c)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _beside(df: DataFrame, item: (_coconut.typing.Tuple[str, Column])) -> DataFrame:  #104 (line in Coconut source)
    name, column = item  #105 (line in Coconut source)
    joined = (  #106 (line in Coconut source)
        zipTheseColumns(df.columns[name], column) if name in df.columns else column)  #107 (line in Coconut source)
    return _coconut_tail_call_of(insertColumn)(name, joined, df)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside)  #104 (line in Coconut source)


def columnNames(df: DataFrame) -> T.List[str]:  #112 (line in Coconut source)
    """
    columnNames :: DataFrame -> [Text]
    """  #115 (line in Coconut source)
    return list(df.columns)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnNames)  #112 (line in Coconut source)


def insertColumn(name: str, column: _coconut.typing.Union[Column, _coconut.typing.Iterable[T.Any]], df: DataFrame) -> DataFrame:  #119 (line in Coconut source)
    """
    insertColumn :: Text -> Column -> DataFrame -> DataFrame
    -- the data frame with a column (or a list) in place of the one with that
    --  name, or at the end. Shorter columns get missing values
    """  #124 (line in Coconut source)
    new = {**df.columns, name: toColumn(column)}  #125 (line in Coconut source)
    n = max(df.size, columnLength(new[name]))  #126 (line in Coconut source)
    return DataFrame(frozendict({k: expandColumn(n, c) for k, c in new.items()}), n)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertColumn)  #119 (line in Coconut source)


def fromColumns(  #130 (line in Coconut source)
    named: _coconut.typing.Union[T.Mapping[str, _coconut.Union[Column, _coconut.typing.Iterable[T.Any]]], _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut.typing.Union[Column, _coconut.typing.Iterable[T.Any]]])]]  #131 (line in Coconut source)
    ) -> DataFrame:  #132 (line in Coconut source)
    """
    fromColumns :: [(Text, Column)] -> DataFrame
    -- from pairs of a name and a column, or a list of its values; or a dict of those
    """  #136 (line in Coconut source)
    pairs: T.Any = named.items() if (isinstance)(named, T.Mapping) else named  #137 (line in Coconut source)
    columns: T.Dict[str, Column] = {name: toColumn(values) for name, values in pairs}  #138 (line in Coconut source)
    n = max(map(columnLength, columns.values()), default=0)  #139 (line in Coconut source)
    return DataFrame(  #140 (line in Coconut source)
        frozendict({k: expandColumn(n, c) for k, c in columns.items()}), n)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromColumns)  #130 (line in Coconut source)


def mkColumn(name: str, xs: _coconut.typing.Iterable[T.Any], tp: Type=None) -> (_coconut.typing.Tuple[str, Column]):  #145 (line in Coconut source)
    """
    mkColumn, (=:) :: Columnable a => Text -> [a] -> (Text, Column)
    """  #148 (line in Coconut source)
    return (name, fromList(xs, tp))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkColumn)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def getColumn(name: str, df: DataFrame) -> Maybe[Column]:  #152 (line in Coconut source)
    """
    getColumn :: Text -> DataFrame -> Maybe Column
    """  #155 (line in Coconut source)
    if name in df.columns:  #156 (line in Coconut source)
        return _coconut_tail_call_of(Just)(df.columns[name])  #156 (line in Coconut source)
    return nothing  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getColumn)  #152 (line in Coconut source)


def unsafeGetColumn(name: str, df: DataFrame, function: str="") -> Column:  #159 (line in Coconut source)
    """
    unsafeGetColumn :: Text -> DataFrame -> Column
    -- the column, or a ColumnsNotFoundException, for the function that's given
    """  #163 (line in Coconut source)
    if name not in df.columns:  #164 (line in Coconut source)
        raise ColumnsNotFoundException([name,], function, columnNames(df))  #165 (line in Coconut source)
    return df.columns[name]  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeGetColumn)  #159 (line in Coconut source)


def null(df: DataFrame) -> bool:  #169 (line in Coconut source)
    """
    null :: DataFrame -> Bool
    -- whether it has no columns
    """  #173 (line in Coconut source)
    return not df.columns  #174 (line in Coconut source)


# Showing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #169 (line in Coconut source)


class _coconut_union_NestedFormat(_coconut.union_base):  #180 (line in Coconut source)
    """
    data NestedFormat
        = NestedDimensions | NestedSchema | NestedCustom (DataFrame -> Text)
    -- how data frames in the cells of others are shown
    """  #185 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NestedDimensions], _coconut.typing.Type[NestedSchema], _coconut.typing.Type[NestedCustom]], ...]]'  #180 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NestedFormat]]'  #180 (line in Coconut source)
    else:  #180 (line in Coconut source)
        _coconut_union_variants = ('NestedDimensions', 'NestedSchema', 'NestedCustom')  #180 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NestedFormat = _coconut.class_named(_coconut_py_str('NestedFormat'))(_coconut_union_NestedFormat)  #180 (line in Coconut source)
class NestedDimensions(_coconut_union_NestedFormat, _coconut.collections.namedtuple("NestedDimensions", ()), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ()  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)

class NestedSchema(_coconut_union_NestedFormat, _coconut.collections.namedtuple("NestedSchema", ()), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ()  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

class NestedCustom(_coconut_union_NestedFormat, _coconut.NamedTuple("NestedCustom", [("function", '_coconut.typing.Callable[[DataFrame], str]')]), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('function',)  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        function: _coconut.typing.Callable[[DataFrame], str]  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (function,) = _coconut.data_field_getters(1)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('function',))  #188 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    NestedFormat: _coconut.typing.TypeAlias = NestedDimensions | NestedSchema | NestedCustom  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    _coconut_union_NestedFormat.__union_variants__ = (NestedDimensions, NestedSchema, NestedCustom)  #180 (line in Coconut source)
    _coconut_union_NestedFormat.__union__ = _coconut_union_NestedFormat  #180 (line in Coconut source)
    NestedFormat = _coconut_union_NestedFormat  #180 (line in Coconut source)

class _coconut_union_ColumnFormatter(_coconut.union_base):  #191 (line in Coconut source)
    """
    data ColumnFormatter
        = TypedFormatter CellFormatter | ColFloatFormatter FloatFormat
        | ColIntFormatter IntFormat
    """  #196 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    if TYPE_CHECKING:  #191 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TypedFormatter], _coconut.typing.Type[ColFloatFormatter], _coconut.typing.Type[ColIntFormatter]], ...]]'  #191 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColumnFormatter]]'  #191 (line in Coconut source)
    else:  #191 (line in Coconut source)
        _coconut_union_variants = ('TypedFormatter', 'ColFloatFormatter', 'ColIntFormatter')  #191 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ColumnFormatter = _coconut.class_named(_coconut_py_str('ColumnFormatter'))(_coconut_union_ColumnFormatter)  #191 (line in Coconut source)
class TypedFormatter(_coconut_union_ColumnFormatter, _coconut.NamedTuple("TypedFormatter", [("tp", 'Type'), ("function", '_coconut.typing.Callable[[T.Any], str]')]), _coconut.union_variant):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ('tp', 'function')  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        tp: Type  #197 (line in Coconut source)
        function: _coconut.typing.Callable[[T.Any], str]  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, function,) = _coconut.data_field_getters(2)  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'function'))  #197 (line in Coconut source)
class ColFloatFormatter(_coconut_union_ColumnFormatter, _coconut.NamedTuple("ColFloatFormatter", [("floats", 'FloatFormat')]), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('floats',)  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        floats: FloatFormat  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (floats,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('floats',))  #198 (line in Coconut source)
class ColIntFormatter(_coconut_union_ColumnFormatter, _coconut.NamedTuple("ColIntFormatter", [("ints", 'IntFormat')]), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('ints',)  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        ints: IntFormat  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ints,) = _coconut.data_field_getters(1)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ints',))  #199 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    ColumnFormatter: _coconut.typing.TypeAlias = TypedFormatter | ColFloatFormatter | ColIntFormatter  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    _coconut_union_ColumnFormatter.__union_variants__ = (TypedFormatter, ColFloatFormatter, ColIntFormatter)  #191 (line in Coconut source)
    _coconut_union_ColumnFormatter.__union__ = _coconut_union_ColumnFormatter  #191 (line in Coconut source)
    ColumnFormatter = _coconut_union_ColumnFormatter  #191 (line in Coconut source)

class DisplayOptions(_coconut.NamedTuple("DisplayOptions", [("displayMaxRows", 'Maybe[int]'), ("displayMaxColumns", 'Maybe[int]'), ("displayMaxCellWidth", 'Maybe[int]'), ("displayFloatFormat", 'FloatFormat'), ("displayIntFormat", 'IntFormat'), ("displayNestedFormat", 'NestedFormat'), ("displayNullText", 'str'), ("displayShowFooter", 'bool'), ("displayTypeFormatters", 'T.Mapping[T.Any, _coconut.typing.Callable[[T.Any], str]]'), ("displayColumnFormatters", 'T.Mapping[str, ColumnFormatter]')])):  #202 (line in Coconut source)
    """
    data DisplayOptions
    """  #216 (line in Coconut source)


    #: defaultDisplayOptions :: DisplayOptions
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('displayMaxRows', 'displayMaxColumns', 'displayMaxCellWidth', 'displayFloatFormat', 'displayIntFormat', 'displayNestedFormat', 'displayNullText', 'displayShowFooter', 'displayTypeFormatters', 'displayColumnFormatters')  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        displayMaxRows: Maybe[int]  #202 (line in Coconut source)
        displayMaxColumns: Maybe[int]  #202 (line in Coconut source)
        displayMaxCellWidth: Maybe[int]  #202 (line in Coconut source)
        displayFloatFormat: FloatFormat  #202 (line in Coconut source)
        displayIntFormat: IntFormat  #202 (line in Coconut source)
        displayNestedFormat: NestedFormat  #202 (line in Coconut source)
        displayNullText: str  #202 (line in Coconut source)
        displayShowFooter: bool  #202 (line in Coconut source)
        displayTypeFormatters: T.Mapping[T.Any, _coconut.typing.Callable[[T.Any], str]]  #202 (line in Coconut source)
        displayColumnFormatters: T.Mapping[str, ColumnFormatter]  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (displayMaxRows, displayMaxColumns, displayMaxCellWidth, displayFloatFormat, displayIntFormat, displayNestedFormat, displayNullText, displayShowFooter, displayTypeFormatters, displayColumnFormatters,) = _coconut.data_field_getters(10)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)
    def __new__(cls,  #202 (line in Coconut source)
        displayMaxRows: Maybe[int]=Just(20),  #203 (line in Coconut source)
        displayMaxColumns: Maybe[int]=Just(10),  #204 (line in Coconut source)
        displayMaxCellWidth: Maybe[int]=Just(30),  #205 (line in Coconut source)
        displayFloatFormat: FloatFormat=DefaultFloat(),  #206 (line in Coconut source)
        displayIntFormat: IntFormat=DefaultInt(),  #207 (line in Coconut source)
        displayNestedFormat: NestedFormat=NestedDimensions(),  #208 (line in Coconut source)
        displayNullText: str="null",  #209 (line in Coconut source)
        displayShowFooter: bool=True,  #210 (line in Coconut source)
        displayTypeFormatters: T.Mapping[T.Any, _coconut.typing.Callable[[T.Any], str]]=_coconut_frozendict(),  #211 (line in Coconut source)
        displayColumnFormatters: T.Mapping[str, ColumnFormatter]=_coconut_frozendict()):  #212 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (displayMaxRows, displayMaxColumns, displayMaxCellWidth, displayFloatFormat, displayIntFormat, displayNestedFormat, displayNullText, displayShowFooter, displayTypeFormatters, displayColumnFormatters))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #202 (line in Coconut source)
        _field_defaults = {"displayMaxRows": __new__.__defaults__[0], "displayMaxColumns": __new__.__defaults__[1], "displayMaxCellWidth": __new__.__defaults__[2], "displayFloatFormat": __new__.__defaults__[3], "displayIntFormat": __new__.__defaults__[4], "displayNestedFormat": __new__.__defaults__[5], "displayNullText": __new__.__defaults__[6], "displayShowFooter": __new__.__defaults__[7], "displayTypeFormatters": __new__.__defaults__[8], "displayColumnFormatters": __new__.__defaults__[9]}  #202 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('displayMaxRows', 'displayMaxColumns', 'displayMaxCellWidth', 'displayFloatFormat', 'displayIntFormat', 'displayNestedFormat', 'displayNullText', 'displayShowFooter', 'displayTypeFormatters', 'displayColumnFormatters'))  #202 (line in Coconut source)

defaultDisplayOptions: DisplayOptions = DisplayOptions()  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)

#: newtype DisplayOption = DisplayOption (DisplayOptions -> DisplayOptions)
if TYPE_CHECKING:  #223 (line in Coconut source)
    DisplayOption = _coconut.TypeAliasType("DisplayOption", '_coconut.typing.Callable[[DisplayOptions], DisplayOptions]')  # type: _coconut.typing.TypeAlias  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    DisplayOption = _coconut_type_alias('DisplayOption', '_coconut.typing.Callable[[DisplayOptions], DisplayOptions]', _coconut.globals())  #223 (line in Coconut source)



def applyDisplayOptions(  #226 (line in Coconut source)
    options: _coconut.typing.Sequence[DisplayOption],  #227 (line in Coconut source)
    base: DisplayOptions  #228 (line in Coconut source)
    ) -> DisplayOptions:  #229 (line in Coconut source)
    """
    applyDisplayOptions :: [DisplayOption] -> DisplayOptions -> DisplayOptions
    """  #232 (line in Coconut source)
    return reduce(lambda opts, option: option(opts), options, base)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyDisplayOptions)  #226 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _limit(n: int) -> Maybe[int]:  #236 (line in Coconut source)
    if n > 0:  #236 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n)  #236 (line in Coconut source)
    return nothing  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #236 (line in Coconut source)


def rows(n: int) -> DisplayOption:  #239 (line in Coconut source)
    """
    rows, cols, cellWidth :: Int -> DisplayOption
    -- at most this many rows; 0 is for all of them
    """  #243 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", displayMaxRows=_limit(n))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows)  #239 (line in Coconut source)


def cols(n: int) -> DisplayOption:  #247 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", displayMaxColumns=_limit(n))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cols)  #247 (line in Coconut source)


def cellWidth(n: int) -> DisplayOption:  #250 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", displayMaxCellWidth=_limit(n))  #250 (line in Coconut source)


#: allRows, allCols, allWidth, noTruncate :: DisplayOption
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cellWidth)  #250 (line in Coconut source)


allRows: DisplayOption = rows(0)  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)
allCols: DisplayOption = cols(0)  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)
allWidth: DisplayOption = cellWidth(0)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)
noTruncate: DisplayOption = _coconut_base_compose(allRows, (allCols, 0, False), (allWidth, 0, False))  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)


def withFloatFormat(fmt: FloatFormat) -> DisplayOption:  #260 (line in Coconut source)
    """
    withFloatFormat :: FloatFormat -> DisplayOption
    """  #263 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", displayFloatFormat=fmt)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFloatFormat)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def fixed(n: int) -> DisplayOption:  #267 (line in Coconut source)
    """
    fixed, scientific, significant, percent, fraction, mixedFraction
        :: Int -> DisplayOption
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(withFloatFormat)(Fixed(n))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def scientific(n: int) -> DisplayOption:  #275 (line in Coconut source)
    return _coconut_tail_call_of(withFloatFormat)(Scientific(n))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scientific)  #275 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def significant(n: int) -> DisplayOption:  #278 (line in Coconut source)
    return _coconut_tail_call_of(withFloatFormat)(Significant(n))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(significant)  #278 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def percent(n: int) -> DisplayOption:  #281 (line in Coconut source)
    return _coconut_tail_call_of(withFloatFormat)(Percent(n))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(percent)  #281 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def fraction(n: int) -> DisplayOption:  #284 (line in Coconut source)
    return _coconut_tail_call_of(withFloatFormat)(Fraction(n))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fraction)  #284 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def mixedFraction(n: int) -> DisplayOption:  #287 (line in Coconut source)
    return _coconut_tail_call_of(withFloatFormat)(MixedFraction(n))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixedFraction)  #287 (line in Coconut source)


def thousands(separator: str) -> DisplayOption:  #290 (line in Coconut source)
    """
    thousands :: Char -> DisplayOption
    """  #293 (line in Coconut source)
    return lambda o: o._replace(  #294 (line in Coconut source)
        displayFloatFormat=WithThousands(separator, o.displayFloatFormat),  #295 (line in Coconut source)
        displayIntFormat=IntThousands(separator))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thousands)  #290 (line in Coconut source)


def withIntFormat(fmt: IntFormat) -> DisplayOption:  #300 (line in Coconut source)
    """
    withIntFormat :: IntFormat -> DisplayOption
    """  #303 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", displayIntFormat=fmt)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withIntFormat)  #300 (line in Coconut source)


def withNestedFormat(fmt: NestedFormat) -> DisplayOption:  #307 (line in Coconut source)
    """
    withNestedFormat :: NestedFormat -> DisplayOption
    """  #310 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", displayNestedFormat=fmt)  #311 (line in Coconut source)


#: nestedSchema :: DisplayOption
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNestedFormat)  #307 (line in Coconut source)


nestedSchema: DisplayOption = withNestedFormat(NestedSchema())  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)


def withNullText(text: str) -> DisplayOption:  #318 (line in Coconut source)
    """
    withNullText :: Text -> DisplayOption
    """  #321 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", displayNullText=text)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNullText)  #318 (line in Coconut source)


def withFooter(shown: bool) -> DisplayOption:  #325 (line in Coconut source)
    """
    withFooter :: Bool -> DisplayOption
    """  #328 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", displayShowFooter=shown)  #329 (line in Coconut source)


#: noFooter :: DisplayOption
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFooter)  #325 (line in Coconut source)


noFooter: DisplayOption = withFooter(False)  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)


def formatType(tp: Type, function: _coconut.typing.Callable[[T.Any], str]) -> DisplayOption:  #336 (line in Coconut source)
    """
    formatType :: Typeable a => (a -> Text) -> DisplayOption
    -- every value of this type with this function
    """  #340 (line in Coconut source)
    return lambda o: o._replace(  #341 (line in Coconut source)
        displayTypeFormatters=frozendict({**o.displayTypeFormatters, tp: function}))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatType)  #336 (line in Coconut source)


def _format_column(name: str, formatter: ColumnFormatter) -> DisplayOption:  #346 (line in Coconut source)
    return lambda o: o._replace(  #347 (line in Coconut source)
        displayColumnFormatters=frozendict(  #348 (line in Coconut source)
            {**o.displayColumnFormatters, name: formatter}))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_column)  #346 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def formatCol(name: str, function: _coconut.typing.Callable[[T.Any], str], tp: Type=T.Any) -> DisplayOption:  #354 (line in Coconut source)
    """
    formatCol :: Typeable a => Text -> (a -> Text) -> DisplayOption
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_format_column)(name, TypedFormatter(tp, function))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatCol)  #354 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def formatColFloat(name: str, fmt: FloatFormat) -> DisplayOption:  #361 (line in Coconut source)
    """
    formatColFloat :: Text -> FloatFormat -> DisplayOption
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(_format_column)(name, ColFloatFormatter(fmt))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatColFloat)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def formatColInt(name: str, fmt: IntFormat) -> DisplayOption:  #368 (line in Coconut source)
    """
    formatColInt :: Text -> IntFormat -> DisplayOption
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(_format_column)(name, ColIntFormatter(fmt))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatColInt)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def toMarkdown(df: DataFrame) -> str:  #375 (line in Coconut source)
    """
    toMarkdown :: DataFrame -> Text
    -- all of it, as a table in Markdown
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(toMarkdownWith)([], df)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMarkdown)  #375 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def toMarkdownWith(options: _coconut.typing.Sequence[DisplayOption], df: DataFrame) -> str:  #383 (line in Coconut source)
    """
    toMarkdownWith :: [DisplayOption] -> DataFrame -> Text
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(  #387 (line in Coconut source)
        Markdown(),  #388 (line in Coconut source)
        applyDisplayOptions([noTruncate, noFooter, *options], defaultDisplayOptions),  #389 (line in Coconut source)
        df)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMarkdownWith)  #383 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def toTextWith(options: _coconut.typing.Sequence[DisplayOption], df: DataFrame) -> str:  #394 (line in Coconut source)
    """
    toTextWith :: [DisplayOption] -> DataFrame -> Text
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(Plain(), applyDisplayOptions(options, defaultDisplayOptions), df)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTextWith)  #394 (line in Coconut source)


def renderWith(fmt: RenderFormat, options: DisplayOptions, df: DataFrame) -> str:  #401 (line in Coconut source)
    """
    renderWith :: RenderFormat -> DisplayOptions -> DataFrame -> Text
    """  #404 (line in Coconut source)
    shown = (  #405 (line in Coconut source)
        min(df.size, options.displayMaxRows.x)  #406 (line in Coconut source)
        if (isinstance)(options.displayMaxRows, Just) else df.size)  #407 (line in Coconut source)
    names = columnNames(df)  #409 (line in Coconut source)
    before, after = _picked(options.displayMaxColumns, names)  #410 (line in Coconut source)
    elided = len(before) + len(after) < len(names)  #411 (line in Coconut source)
    table = (  #412 (line in Coconut source)
        [_described(options, shown, name, df) for name in before]  #413 (line in Coconut source)
        + ([("…", "…", ["…",] * shown),] if elided else [])  #414 (line in Coconut source)
        + [_described(options, shown, name, df) for name in after])  #415 (line in Coconut source)
    clip = _coconut_partial(_clipped, options.displayMaxCellWidth)  #417 (line in Coconut source)
    return showTable(  #418 (line in Coconut source)
        fmt,  #419 (line in Coconut source)
        [clip(name) for name, _, _ in table],  #420 (line in Coconut source)
        [clip(kind) for _, kind, _ in table],  #421 (line in Coconut source)
        [[clip(cell) for cell in cells] for _, _, cells in table]  #422 (line in Coconut source)
        ) + (  #423 (line in Coconut source)
        _footer(shown, df.size, len(before) + len(after), len(names))  #424 (line in Coconut source)
        if (isinstance)(fmt, Plain) and options.displayShowFooter else "")  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderWith)  #401 (line in Coconut source)


def _described(  #429 (line in Coconut source)
    options: DisplayOptions,  #430 (line in Coconut source)
    n: int,  #431 (line in Coconut source)
    name: str,  #432 (line in Coconut source)
    df: DataFrame) -> (  #433 (line in Coconut source)
    _coconut.typing.Tuple[str, str, T.List[str]]):  #434 (line in Coconut source)
    column = df.columns[name]  #435 (line in Coconut source)
    return (  #436 (line in Coconut source)
        name,  #437 (line in Coconut source)
        columnTypeString(column), [  #438 (line in Coconut source)
            formatElement(options, name, column.tp, x)  #440 (line in Coconut source)
            for x in column.values[:n]])  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #429 (line in Coconut source)


if TYPE_CHECKING:  #446 (line in Coconut source)
    def _picked(limit: Maybe[int], names: T.List[str]) -> (_coconut.typing.Tuple[T.List[str], T.List[str]]):  #446 (line in Coconut source)
        """The first and the last columns, if there are too many."""  #446 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #449 (line in Coconut source)
        if _coconut.isinstance(limit, Just):  #449 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Just)(limit))[0]  #449 (line in Coconut source)
            if len(names) > n + 1:  #449 (line in Coconut source)
                return (names[:(n + 1) // 2], names[len(names) - (n - (n + 1) // 2):])  #450 (line in Coconut source)
        return (names, [])  #451 (line in Coconut source)


else:  #446 (line in Coconut source)
    @_coconut_match_params('1 limit, names', {"limit": 'Maybe[int]', "names": 'T.List[str]', "return": '(_coconut.typing.Tuple[T.List[str], T.List[str]])'})  #446 (line in Coconut source)
    def _picked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #446 (line in Coconut source)
        """The first and the last columns, if there are too many."""  #446 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #446 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #446 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #446 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #446 (line in Coconut source)
        if not _coconut_match_check_1:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)):  #449 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #449 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #449 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #449 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #449 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_10  #449 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #449 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #449 (line in Coconut source)
                        if not _coconut_match_kwargs:  #449 (line in Coconut source)
                            _coconut_match_check_1 = True  #449 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #449 (line in Coconut source)
                        _coconut_match_check_1 = None  #449 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #449 (line in Coconut source)
            if _coconut_match_check_1:  #449 (line in Coconut source)
                n = _coconut_match_set_name_n  #449 (line in Coconut source)
                names = _coconut_match_set_name_names  #449 (line in Coconut source)
                if len(names) > n + 1:  #449 (line in Coconut source)

                    return (names[:(n + 1) // 2], names[len(names) - (n - (n + 1) // 2):])  #450 (line in Coconut source)
                else:  #449 (line in Coconut source)
                    _coconut_match_check_1 = False  #449 (line in Coconut source)

        if not _coconut_match_check_1:  #451 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #451 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)):  #451 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #451 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_12  #451 (line in Coconut source)
                if not _coconut_match_kwargs:  #451 (line in Coconut source)
                    _coconut_match_check_1 = True  #451 (line in Coconut source)
            if _coconut_match_check_1:  #451 (line in Coconut source)
                names = _coconut_match_set_name_names  #451 (line in Coconut source)

                return (names, [])  #451 (line in Coconut source)



        if not _coconut_match_check_1:  #446 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _picked', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #446 (line in Coconut source)




if TYPE_CHECKING:  #454 (line in Coconut source)
    def _clipped(limit: Maybe[int], text: str) -> str:  #454 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #456 (line in Coconut source)
        if _coconut.isinstance(limit, Just):  #456 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Just)(limit))[0]  #456 (line in Coconut source)
            if len(text) > n:  #456 (line in Coconut source)
                return text[:n - 1] + "…"  #456 (line in Coconut source)
        return text  #457 (line in Coconut source)


else:  #454 (line in Coconut source)
    @_coconut_match_params('1 limit, text', {"limit": 'Maybe[int]', "text": 'str', "return": 'str'})  #454 (line in Coconut source)
    def _clipped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #454 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #454 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #454 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #454 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #454 (line in Coconut source)
        if not _coconut_match_check_2:  #456 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #456 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #456 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #456 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #456 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #456 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #456 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_14  #456 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #456 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_15[0]  #456 (line in Coconut source)
                        if not _coconut_match_kwargs:  #456 (line in Coconut source)
                            _coconut_match_check_2 = True  #456 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #456 (line in Coconut source)
                        _coconut_match_check_2 = None  #456 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #456 (line in Coconut source)
            if _coconut_match_check_2:  #456 (line in Coconut source)
                n = _coconut_match_set_name_n  #456 (line in Coconut source)
                text = _coconut_match_set_name_text  #456 (line in Coconut source)
                if len(text) > n:  #456 (line in Coconut source)

                    return text[:n - 1] + "…"  #456 (line in Coconut source)
                else:  #456 (line in Coconut source)
                    _coconut_match_check_2 = False  #456 (line in Coconut source)

        if not _coconut_match_check_2:  #457 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #457 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #457 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_16  #457 (line in Coconut source)
                if not _coconut_match_kwargs:  #457 (line in Coconut source)
                    _coconut_match_check_2 = True  #457 (line in Coconut source)
            if _coconut_match_check_2:  #457 (line in Coconut source)
                text = _coconut_match_set_name_text  #457 (line in Coconut source)

                return text  #457 (line in Coconut source)



        if not _coconut_match_check_2:  #454 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clipped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #454 (line in Coconut source)




if TYPE_CHECKING:  #460 (line in Coconut source)
    def _footer(shownRows: int, allRows: int, shownColumns: int, allColumns: int) -> str:  #460 (line in Coconut source)

        if shownRows < allRows and shownColumns < allColumns:  #462 (line in Coconut source)
            _coconut_case_r_0 = shownRows  #462 (line in Coconut source)
            _coconut_case_all_r_0 = allRows  #462 (line in Coconut source)
            _coconut_case_c_0 = shownColumns  #462 (line in Coconut source)
            _coconut_case_all_c_0 = allColumns  #462 (line in Coconut source)
            return f"\nShowing {_coconut_case_r_0} of {_coconut_case_all_r_0} rows, {_coconut_case_c_0} of {_coconut_case_all_c_0} columns"  #463 (line in Coconut source)
        if shownRows < allRows:  #464 (line in Coconut source)
            _coconut_case_r_1 = shownRows  #464 (line in Coconut source)
            _coconut_case_all_r_1 = allRows  #464 (line in Coconut source)
            return f"\nShowing {_coconut_case_r_1} rows out of {_coconut_case_all_r_1}"  #464 (line in Coconut source)
        if shownColumns < allColumns:  #465 (line in Coconut source)
            _coconut_case_c_1 = shownColumns  #465 (line in Coconut source)
            _coconut_case_all_c_1 = allColumns  #465 (line in Coconut source)
            return f"\nShowing {_coconut_case_c_1} of {_coconut_case_all_c_1} columns"  #465 (line in Coconut source)
        return ""  #466 (line in Coconut source)


else:  #460 (line in Coconut source)
    @_coconut_match_params('4 shownRows, allRows, shownColumns, allColumns', {"shownRows": 'int', "allRows": 'int', "shownColumns": 'int', "allColumns": 'int', "return": 'str'})  #460 (line in Coconut source)
    def _footer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #460 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #460 (line in Coconut source)
        if not _coconut_match_check_3:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("all_r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("all_c" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #462 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("all_r")  #462 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #462 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("all_c")  #462 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_17  #462 (line in Coconut source)
                _coconut_match_set_name_all_r = _coconut_match_temp_18  #462 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_19  #462 (line in Coconut source)
                _coconut_match_set_name_all_c = _coconut_match_temp_20  #462 (line in Coconut source)
                if not _coconut_match_kwargs:  #462 (line in Coconut source)
                    _coconut_match_check_3 = True  #462 (line in Coconut source)
            if _coconut_match_check_3:  #462 (line in Coconut source)
                r = _coconut_match_set_name_r  #462 (line in Coconut source)
                all_r = _coconut_match_set_name_all_r  #462 (line in Coconut source)
                c = _coconut_match_set_name_c  #462 (line in Coconut source)
                all_c = _coconut_match_set_name_all_c  #462 (line in Coconut source)
                if r < all_r and c < all_c:  #462 (line in Coconut source)

                    return f"\nShowing {r} of {all_r} rows, {c} of {all_c} columns"  #463 (line in Coconut source)
                else:  #462 (line in Coconut source)
                    _coconut_match_check_3 = False  #462 (line in Coconut source)

        if not _coconut_match_check_3:  #464 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #464 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("all_r" not in _coconut_match_kwargs):  #464 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #464 (line in Coconut source)
                _coconut_match_set_name_all_r = _coconut_match_args[1]  #464 (line in Coconut source)
                if not _coconut_match_kwargs:  #464 (line in Coconut source)
                    _coconut_match_check_3 = True  #464 (line in Coconut source)
            if _coconut_match_check_3:  #464 (line in Coconut source)
                r = _coconut_match_set_name_r  #464 (line in Coconut source)
                all_r = _coconut_match_set_name_all_r  #464 (line in Coconut source)
                if r < all_r:  #464 (line in Coconut source)

                    return f"\nShowing {r} rows out of {all_r}"  #464 (line in Coconut source)
                else:  #464 (line in Coconut source)
                    _coconut_match_check_3 = False  #464 (line in Coconut source)

        if not _coconut_match_check_3:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("all_c" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #465 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("all_c")  #465 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_21  #465 (line in Coconut source)
                _coconut_match_set_name_all_c = _coconut_match_temp_22  #465 (line in Coconut source)
                if not _coconut_match_kwargs:  #465 (line in Coconut source)
                    _coconut_match_check_3 = True  #465 (line in Coconut source)
            if _coconut_match_check_3:  #465 (line in Coconut source)
                c = _coconut_match_set_name_c  #465 (line in Coconut source)
                all_c = _coconut_match_set_name_all_c  #465 (line in Coconut source)
                if c < all_c:  #465 (line in Coconut source)

                    return f"\nShowing {c} of {all_c} columns"  #465 (line in Coconut source)
                else:  #465 (line in Coconut source)
                    _coconut_match_check_3 = False  #465 (line in Coconut source)

        if not _coconut_match_check_3:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 4:  #466 (line in Coconut source)
                if not _coconut_match_kwargs:  #466 (line in Coconut source)
                    _coconut_match_check_3 = True  #466 (line in Coconut source)
            if _coconut_match_check_3:  #466 (line in Coconut source)

                return ""  #466 (line in Coconut source)



        if _coconut_match_check_3 is False:  #460 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _footer', _coconut_match_args, _coconut_match_kwargs)  #460 (line in Coconut source)




@_coconut_tco  #469 (line in Coconut source)
def formatElement(  #469 (line in Coconut source)
    options: DisplayOptions,  #470 (line in Coconut source)
    name: str,  #471 (line in Coconut source)
    tp: Type,  #472 (line in Coconut source)
    x: T.Any  #473 (line in Coconut source)
    ) -> str:  #474 (line in Coconut source)
    """An element's text: as its column's formatter has it, or its type's, or as usual."""  #475 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := (_format_with(options.displayColumnFormatters[name], tp, x)  #477 (line in Coconut source)
        if name in options.displayColumnFormatters else None)) is None:  #478 (line in Coconut source)
        if tp in options.displayTypeFormatters:  #481 (line in Coconut source)
            return _coconut_tail_call_of(options.displayTypeFormatters[tp])(x)  #480 (line in Coconut source)
        if isNullable(tp):  #482 (line in Coconut source)
            return _coconut_tail_call_of(_format_maybe)(options, name, baseType(tp), x)  #482 (line in Coconut source)
        return _coconut_tail_call_of(formatValue)(options, x)  #483 (line in Coconut source)
    return __coconut_none_coalesce_0__  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatElement)  #469 (line in Coconut source)


if TYPE_CHECKING:  #487 (line in Coconut source)
    @_coconut_tco  #487 (line in Coconut source)
    def _format_maybe(options: DisplayOptions, name: str, tp: Type, x: T.Any) -> str:  #487 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #489 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #489 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #489 (line in Coconut source)
            return formatElement(options, name, tp, _coconut_case_x_0)  #489 (line in Coconut source)
        return options.displayNullText  #490 (line in Coconut source)


else:  #487 (line in Coconut source)
    @_coconut_tco  #487 (line in Coconut source)
    @_coconut_match_params('4 options, name, tp, x', {"options": 'DisplayOptions', "name": 'str', "tp": 'Type', "x": 'T.Any', "return": 'str'})  #487 (line in Coconut source)
    def _format_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #487 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #487 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
        if not _coconut_match_check_4:  #489 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("options" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #489 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #489 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #489 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #489 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3]  #489 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #489 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #489 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #489 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #489 (line in Coconut source)
                        if not _coconut_match_kwargs:  #489 (line in Coconut source)
                            _coconut_match_check_4 = True  #489 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #489 (line in Coconut source)
                        _coconut_match_check_4 = None  #489 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_23, Just, 'Just', 1, ())  #489 (line in Coconut source)
            if _coconut_match_check_4:  #489 (line in Coconut source)
                options = _coconut_match_set_name_options  #489 (line in Coconut source)
                name = _coconut_match_set_name_name  #489 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #489 (line in Coconut source)
                x = _coconut_match_set_name_x  #489 (line in Coconut source)

                return _coconut_tail_call_of(formatElement)(options, name, tp, x)  #489 (line in Coconut source)

        if not _coconut_match_check_4:  #490 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("options" not in _coconut_match_kwargs):  #490 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #490 (line in Coconut source)
                if not _coconut_match_kwargs:  #490 (line in Coconut source)
                    _coconut_match_check_4 = True  #490 (line in Coconut source)
            if _coconut_match_check_4:  #490 (line in Coconut source)
                options = _coconut_match_set_name_options  #490 (line in Coconut source)

                return options.displayNullText  #490 (line in Coconut source)



        if not _coconut_match_check_4:  #487 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #487 (line in Coconut source)




if TYPE_CHECKING:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    def _format_with(formatter: ColumnFormatter, tp: Type, x: T.Any) -> _coconut.typing.Optional[str]:  #493 (line in Coconut source)
        """What a column's formatter makes of a value, if it's for values of this type."""  #493 (line in Coconut source)

        if _coconut.isinstance(formatter, TypedFormatter):  #496 (line in Coconut source)
            for_tp = formatter.tp  #496 (line in Coconut source)
            function = formatter.function  #496 (line in Coconut source)
            _coconut_case_x_1 = x  #496 (line in Coconut source)
            if for_tp in (tp, T.Any):  #496 (line in Coconut source)
                return None if isNullable(tp) and for_tp is T.Any else function(_coconut_case_x_1)  #497 (line in Coconut source)
        _coconut_case_item_0 = x  #498 (line in Coconut source)
        if _coconut.isinstance(formatter, ColFloatFormatter) and _coconut.bool():  #498 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, float)  #498 (line in Coconut source)
            floats = formatter.floats  #498 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_0  #498 (line in Coconut source)
            return formatDouble(floats, _coconut_case_x_2)  #498 (line in Coconut source)
        _coconut_case_item_1 = x  #499 (line in Coconut source)
        if _coconut.isinstance(formatter, ColIntFormatter) and _coconut.bool():  #499 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, int)  #499 (line in Coconut source)
            ints = formatter.ints  #499 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_1  #499 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_x_3, bool):  #499 (line in Coconut source)
                return formatInteger(ints, _coconut_case_x_3)  #500 (line in Coconut source)
        return None  #501 (line in Coconut source)


else:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    @_coconut_match_params('1 formatter, tp, x', {"formatter": 'ColumnFormatter', "tp": 'Type', "x": 'T.Any', "return": '_coconut.typing.Optional[str]'})  #493 (line in Coconut source)
    def _format_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #493 (line in Coconut source)
        """What a column's formatter makes of a value, if it's for values of this type."""  #493 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #493 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #493 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #493 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #493 (line in Coconut source)
        if not _coconut_match_check_5:  #496 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #496 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #496 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #496 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #496 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #496 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TypedFormatter):  #496 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is TypedFormatter and _coconut.len(_coconut_match_temp_25) == 2 else _coconut_match_data_fields(_coconut_match_temp_25, TypedFormatter, 'TypedFormatter', 2)  #496 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26  #496 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #496 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #496 (line in Coconut source)
                        _coconut_match_set_name_for_tp = _coconut_match_temp_28[0]  #496 (line in Coconut source)
                        _coconut_match_set_name_function = _coconut_match_temp_28[1]  #496 (line in Coconut source)
                        if not _coconut_match_kwargs:  #496 (line in Coconut source)
                            _coconut_match_check_5 = True  #496 (line in Coconut source)
            if _coconut_match_check_5:  #496 (line in Coconut source)
                for_tp = _coconut_match_set_name_for_tp  #496 (line in Coconut source)
                function = _coconut_match_set_name_function  #496 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #496 (line in Coconut source)
                x = _coconut_match_set_name_x  #496 (line in Coconut source)
                if for_tp in (tp, T.Any):  #496 (line in Coconut source)

                    if isNullable(tp) and for_tp is T.Any:  #497 (line in Coconut source)
                        return None  #497 (line in Coconut source)
                    return _coconut_tail_call_of(function)(x)  #497 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    _coconut_match_check_5 = False  #496 (line in Coconut source)

        if not _coconut_match_check_5:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #498 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, ColFloatFormatter):  #498 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is ColFloatFormatter and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, ColFloatFormatter, 'ColFloatFormatter', 1)  #498 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #498 (line in Coconut source)
                        _coconut_match_set_name_floats = _coconut_match_temp_31[0]  #498 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_30, float):  #498 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_30  #498 (line in Coconut source)
                            if not _coconut_match_kwargs:  #498 (line in Coconut source)
                                _coconut_match_check_5 = True  #498 (line in Coconut source)
            if _coconut_match_check_5:  #498 (line in Coconut source)
                floats = _coconut_match_set_name_floats  #498 (line in Coconut source)
                x = _coconut_match_set_name_x  #498 (line in Coconut source)

                return _coconut_tail_call_of(formatDouble)(floats, x)  #498 (line in Coconut source)

        if not _coconut_match_check_5:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #499 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, ColIntFormatter):  #499 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is ColIntFormatter and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, ColIntFormatter, 'ColIntFormatter', 1)  #499 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #499 (line in Coconut source)
                        _coconut_match_set_name_ints = _coconut_match_temp_34[0]  #499 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_33, int):  #499 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_33  #499 (line in Coconut source)
                            if not _coconut_match_kwargs:  #499 (line in Coconut source)
                                _coconut_match_check_5 = True  #499 (line in Coconut source)
            if _coconut_match_check_5:  #499 (line in Coconut source)
                ints = _coconut_match_set_name_ints  #499 (line in Coconut source)
                x = _coconut_match_set_name_x  #499 (line in Coconut source)
                if not (_coconut.isinstance)(x, bool):  #499 (line in Coconut source)

                    return _coconut_tail_call_of(formatInteger)(ints, x)  #500 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut_match_check_5 = False  #499 (line in Coconut source)

        if not _coconut_match_check_5:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 3:  #501 (line in Coconut source)
                if not _coconut_match_kwargs:  #501 (line in Coconut source)
                    _coconut_match_check_5 = True  #501 (line in Coconut source)
            if _coconut_match_check_5:  #501 (line in Coconut source)

                return None  #501 (line in Coconut source)



        if _coconut_match_check_5 is False:  #493 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_with', _coconut_match_args, _coconut_match_kwargs)  #493 (line in Coconut source)




if TYPE_CHECKING:  #504 (line in Coconut source)
    @_coconut_tco  #504 (line in Coconut source)
    def formatValue(options: DisplayOptions, x: T.Any) -> str:  #504 (line in Coconut source)
        """A value's text on its own."""  #504 (line in Coconut source)

        if _coconut.isinstance(x, str):  #507 (line in Coconut source)
            _coconut_case_x_4 = x  #507 (line in Coconut source)
            return _coconut_case_x_4  #507 (line in Coconut source)
        if _coconut.isinstance(x, DataFrame):  #508 (line in Coconut source)
            _coconut_case_x_5 = x  #508 (line in Coconut source)
            return formatNestedDataFrame(options.displayNestedFormat, _coconut_case_x_5)  #509 (line in Coconut source)
        if _coconut.isinstance(x, float):  #510 (line in Coconut source)
            _coconut_case_x_6 = x  #510 (line in Coconut source)
            return formatDouble(options.displayFloatFormat, _coconut_case_x_6)  #510 (line in Coconut source)
        _coconut_case_item_2 = x  #511 (line in Coconut source)
        if _coconut.bool():  #511 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, int)  #511 (line in Coconut source)
            _coconut_case_x_7 = _coconut_case_item_2  #511 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_x_7, bool):  #511 (line in Coconut source)
                return formatInteger(options.displayIntFormat, _coconut_case_x_7)  #512 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #513 (line in Coconut source)
        if _is_json(_coconut_case_x_8):  #513 (line in Coconut source)
            return encode(_coconut_case_x_8).decode("utf-8")  #513 (line in Coconut source)
        _coconut_case_item_3 = x  #514 (line in Coconut source)
        if _coconut.bool():  #514 (line in Coconut source)
            return options.displayNullText  #514 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #515 (line in Coconut source)
        return show(_coconut_case_x_9)  #515 (line in Coconut source)


else:  #504 (line in Coconut source)
    @_coconut_tco  #504 (line in Coconut source)
    @_coconut_match_params('0 options, x', {"options": 'DisplayOptions', "x": 'T.Any', "return": 'str'})  #504 (line in Coconut source)
    def formatValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #504 (line in Coconut source)
        """A value's text on its own."""  #504 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #504 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #504 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #504 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #504 (line in Coconut source)
        if not _coconut_match_check_6:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #507 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #507 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_35, str):  #507 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #507 (line in Coconut source)
                    if not _coconut_match_kwargs:  #507 (line in Coconut source)
                        _coconut_match_check_6 = True  #507 (line in Coconut source)
            if _coconut_match_check_6:  #507 (line in Coconut source)
                x = _coconut_match_set_name_x  #507 (line in Coconut source)

                return x  #507 (line in Coconut source)

        if not _coconut_match_check_6:  #508 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #508 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #508 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #508 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #508 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_36  #508 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_37, DataFrame):  #508 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  #508 (line in Coconut source)
                    if not _coconut_match_kwargs:  #508 (line in Coconut source)
                        _coconut_match_check_6 = True  #508 (line in Coconut source)
            if _coconut_match_check_6:  #508 (line in Coconut source)
                options = _coconut_match_set_name_options  #508 (line in Coconut source)
                x = _coconut_match_set_name_x  #508 (line in Coconut source)

                return _coconut_tail_call_of(formatNestedDataFrame)(options.displayNestedFormat, x)  #509 (line in Coconut source)

        if not _coconut_match_check_6:  #510 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #510 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #510 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #510 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_38  #510 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_39, float):  #510 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #510 (line in Coconut source)
                    if not _coconut_match_kwargs:  #510 (line in Coconut source)
                        _coconut_match_check_6 = True  #510 (line in Coconut source)
            if _coconut_match_check_6:  #510 (line in Coconut source)
                options = _coconut_match_set_name_options  #510 (line in Coconut source)
                x = _coconut_match_set_name_x  #510 (line in Coconut source)

                return _coconut_tail_call_of(formatDouble)(options.displayFloatFormat, x)  #510 (line in Coconut source)

        if not _coconut_match_check_6:  #511 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #511 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #511 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #511 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #511 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_40  #511 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_41, int):  #511 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_41  #511 (line in Coconut source)
                    if not _coconut_match_kwargs:  #511 (line in Coconut source)
                        _coconut_match_check_6 = True  #511 (line in Coconut source)
            if _coconut_match_check_6:  #511 (line in Coconut source)
                options = _coconut_match_set_name_options  #511 (line in Coconut source)
                x = _coconut_match_set_name_x  #511 (line in Coconut source)
                if not (_coconut.isinstance)(x, bool):  #511 (line in Coconut source)

                    return _coconut_tail_call_of(formatInteger)(options.displayIntFormat, x)  #512 (line in Coconut source)
                else:  #511 (line in Coconut source)
                    _coconut_match_check_6 = False  #511 (line in Coconut source)

        if not _coconut_match_check_6:  #513 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #513 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #513 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #513 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #513 (line in Coconut source)
                if not _coconut_match_kwargs:  #513 (line in Coconut source)
                    _coconut_match_check_6 = True  #513 (line in Coconut source)
            if _coconut_match_check_6:  #513 (line in Coconut source)
                x = _coconut_match_set_name_x  #513 (line in Coconut source)
                if _is_json(x):  #513 (line in Coconut source)

                    return _coconut_tail_call_of(encode(x).decode)("utf-8")  #513 (line in Coconut source)
                else:  #513 (line in Coconut source)
                    _coconut_match_check_6 = False  #513 (line in Coconut source)

        if not _coconut_match_check_6:  #514 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #514 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #514 (line in Coconut source)
                if _coconut_match_args[1] == nothing:  #514 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #514 (line in Coconut source)
                    if not _coconut_match_kwargs:  #514 (line in Coconut source)
                        _coconut_match_check_6 = True  #514 (line in Coconut source)
            if _coconut_match_check_6:  #514 (line in Coconut source)
                options = _coconut_match_set_name_options  #514 (line in Coconut source)

                return options.displayNullText  #514 (line in Coconut source)

        if not _coconut_match_check_6:  #515 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #515 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #515 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_43  #515 (line in Coconut source)
                if not _coconut_match_kwargs:  #515 (line in Coconut source)
                    _coconut_match_check_6 = True  #515 (line in Coconut source)
            if _coconut_match_check_6:  #515 (line in Coconut source)
                x = _coconut_match_set_name_x  #515 (line in Coconut source)

                return _coconut_tail_call_of(show)(x)  #515 (line in Coconut source)



        if _coconut_match_check_6 is False:  #504 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formatValue', _coconut_match_args, _coconut_match_kwargs)  #504 (line in Coconut source)




if TYPE_CHECKING:  #518 (line in Coconut source)
    def _is_json(x: T.Any) -> bool:  #518 (line in Coconut source)
        """Whether something is written as JSON: an object, or anything from a JSON file."""  #518 (line in Coconut source)

        _coconut_case_item_4 = x  #521 (line in Coconut source)
        if _coconut.bool():  #521 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #521 (line in Coconut source)
            return True  #521 (line in Coconut source)
        if _coconut.isinstance(x, list):  #522 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #522 (line in Coconut source)
            return bool(_coconut_case_x_11) and all(((isinstance)(y, Value) for y in _coconut_case_x_11))  #522 (line in Coconut source)
        return False  #523 (line in Coconut source)


else:  #518 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #518 (line in Coconut source)
    def _is_json(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #518 (line in Coconut source)
        """Whether something is written as JSON: an object, or anything from a JSON file."""  #518 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #518 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #518 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #518 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #518 (line in Coconut source)
        if not _coconut_match_check_7:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #521 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #521 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_44, (dict, Value)):  #521 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  #521 (line in Coconut source)
                    if not _coconut_match_kwargs:  #521 (line in Coconut source)
                        _coconut_match_check_7 = True  #521 (line in Coconut source)
            if _coconut_match_check_7:  #521 (line in Coconut source)
                x = _coconut_match_set_name_x  #521 (line in Coconut source)

                return True  #521 (line in Coconut source)

        if not _coconut_match_check_7:  #522 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #522 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #522 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #522 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_45, list):  #522 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_45  #522 (line in Coconut source)
                    if not _coconut_match_kwargs:  #522 (line in Coconut source)
                        _coconut_match_check_7 = True  #522 (line in Coconut source)
            if _coconut_match_check_7:  #522 (line in Coconut source)
                x = _coconut_match_set_name_x  #522 (line in Coconut source)

                return bool(x) and all(((isinstance)(y, Value) for y in x))  #522 (line in Coconut source)

        if not _coconut_match_check_7:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 1:  #523 (line in Coconut source)
                if not _coconut_match_kwargs:  #523 (line in Coconut source)
                    _coconut_match_check_7 = True  #523 (line in Coconut source)
            if _coconut_match_check_7:  #523 (line in Coconut source)

                return False  #523 (line in Coconut source)



        if _coconut_match_check_7 is False:  #518 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_json', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)




@_coconut_tco  #526 (line in Coconut source)
def showElement(column: Column, i: int) -> str:  #526 (line in Coconut source)
    """
    showElement :: Column -> Int -> Text
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(formatElement)(defaultDisplayOptions, "", column.tp, column.values[i])  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showElement)  #526 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def summarizeDataFrame(df: DataFrame) -> str:  #533 (line in Coconut source)
    """
    summarizeDataFrame :: DataFrame -> Text
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(formatNestedDataFrame)(NestedDimensions(), df)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(summarizeDataFrame)  #533 (line in Coconut source)


if TYPE_CHECKING:  #540 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    def formatNestedDataFrame(fmt: NestedFormat, df: DataFrame) -> str:  #540 (line in Coconut source)
        """
    formatNestedDataFrame :: NestedFormat -> DataFrame -> Text
    """  #540 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #540 (line in Coconut source)
            if _coconut.isinstance(fmt, NestedDimensions) or _coconut.isinstance(fmt, NestedSchema) or _coconut.isinstance(fmt, NestedCustom):  #540 (line in Coconut source)
                pass  #540 (line in Coconut source)
            else:  #540 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #540 (line in Coconut source)
        if _coconut.isinstance(fmt, NestedDimensions):  #545 (line in Coconut source)
            return f"DataFrame ({df.size} x {len(df.columns)})"  #545 (line in Coconut source)
        if _coconut.isinstance(fmt, NestedSchema):  #546 (line in Coconut source)
            return summarizeDataFrame(df) + (  #546 (line in Coconut source)
                " [" + ", ".join(df.columns) + "]" if df.columns else "")  #547 (line in Coconut source)
        if _coconut.isinstance(fmt, NestedCustom):  #549 (line in Coconut source)
            function = fmt.function  #549 (line in Coconut source)
            return function(df)  #549 (line in Coconut source)


        raise _coconut.NotImplementedError  #540 (line in Coconut source)
else:  #540 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    @_coconut_match_params('1 fmt, df', {"fmt": 'NestedFormat', "df": 'DataFrame', "return": 'str'})  #540 (line in Coconut source)
    def formatNestedDataFrame(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #540 (line in Coconut source)
        """
    formatNestedDataFrame :: NestedFormat -> DataFrame -> Text
    """  #540 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #540 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #540 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #540 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #540 (line in Coconut source)
        if not _coconut_match_check_8:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #545 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("df" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #545 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("df")  #545 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, NestedDimensions):  #545 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is NestedDimensions and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, NestedDimensions, 'NestedDimensions', 0)  #545 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_47  #545 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #545 (line in Coconut source)
                        if not _coconut_match_kwargs:  #545 (line in Coconut source)
                            _coconut_match_check_8 = True  #545 (line in Coconut source)
            if _coconut_match_check_8:  #545 (line in Coconut source)
                df = _coconut_match_set_name_df  #545 (line in Coconut source)

                return f"DataFrame ({df.size} x {len(df.columns)})"  #545 (line in Coconut source)

        if not _coconut_match_check_8:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #546 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("df" in _coconut_match_kwargs)):  #546 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #546 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("df")  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, NestedSchema):  #546 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is NestedSchema and _coconut.len(_coconut_match_temp_49) == 0 else _coconut_match_data_fields(_coconut_match_temp_49, NestedSchema, 'NestedSchema', 0)  #546 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_50  #546 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #546 (line in Coconut source)
                        if not _coconut_match_kwargs:  #546 (line in Coconut source)
                            _coconut_match_check_8 = True  #546 (line in Coconut source)
            if _coconut_match_check_8:  #546 (line in Coconut source)
                df = _coconut_match_set_name_df  #546 (line in Coconut source)

                return summarizeDataFrame(df) + (  #546 (line in Coconut source)
                    " [" + ", ".join(df.columns) + "]" if df.columns else "")  #547 (line in Coconut source)

        if not _coconut_match_check_8:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #549 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("df" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #549 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("df")  #549 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, NestedCustom):  #549 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is NestedCustom and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, NestedCustom, 'NestedCustom', 1)  #549 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_53  #549 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #549 (line in Coconut source)
                        _coconut_match_set_name_function = _coconut_match_temp_54[0]  #549 (line in Coconut source)
                        if not _coconut_match_kwargs:  #549 (line in Coconut source)
                            _coconut_match_check_8 = True  #549 (line in Coconut source)
            if _coconut_match_check_8:  #549 (line in Coconut source)
                function = _coconut_match_set_name_function  #549 (line in Coconut source)
                df = _coconut_match_set_name_df  #549 (line in Coconut source)

                return _coconut_tail_call_of(function)(df)  #549 (line in Coconut source)



        if _coconut_match_check_8 is False:  #540 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formatNestedDataFrame', _coconut_match_args, _coconut_match_kwargs)  #540 (line in Coconut source)




@_coconut_tco  #552 (line in Coconut source)
def toCsv(df: DataFrame) -> str:  #552 (line in Coconut source)
    """
    toCsv :: DataFrame -> Text
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(toSeparated)(",", df)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toCsv)  #552 (line in Coconut source)


def toSeparated(separator: str, df: DataFrame) -> str:  #559 (line in Coconut source)
    """
    toSeparated :: Char -> DataFrame -> Text
    """  #562 (line in Coconut source)
    escape = _coconut_partial(_escape_field, separator)  #563 (line in Coconut source)
    lines = [list(df.columns),] + [  #564 (line in Coconut source)
        [showElement(column, i) for column in df.columns.values()]  #565 (line in Coconut source)
        for i in range(df.size)]  #566 (line in Coconut source)
    return (  #568 (line in Coconut source)
        "".join([separator.join(map(escape, line)) + "\n" for line in lines])  #569 (line in Coconut source)
        if df.columns else "")  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeparated)  #559 (line in Coconut source)


def _escape_field(separator: str, field: str) -> str:  #574 (line in Coconut source)
    return ('"' + field.replace('"', '""') + '"'  #575 (line in Coconut source)
        if any((c in field for c in (separator, '"', "\n", "\r"))) else field)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape_field)  #574 (line in Coconut source)


__all__ = [  #580 (line in Coconut source)
    "allCols",  #581 (line in Coconut source)
    "allRows",  #582 (line in Coconut source)
    "allWidth",  #583 (line in Coconut source)
    "applyDisplayOptions",  #584 (line in Coconut source)
    "cellWidth",  #585 (line in Coconut source)
    "ColFloatFormatter",  #586 (line in Coconut source)
    "ColIntFormatter",  #587 (line in Coconut source)
    "cols",  #588 (line in Coconut source)
    "ColumnFormatter",  #589 (line in Coconut source)
    "columnNames",  #590 (line in Coconut source)
    "DataFrame",  #591 (line in Coconut source)
    "defaultDisplayOptions",  #592 (line in Coconut source)
    "DisplayOption",  #593 (line in Coconut source)
    "DisplayOptions",  #594 (line in Coconut source)
    "empty",  #595 (line in Coconut source)
    "fixed",  #596 (line in Coconut source)
    "formatCol",  #597 (line in Coconut source)
    "formatColFloat",  #598 (line in Coconut source)
    "formatColInt",  #599 (line in Coconut source)
    "formatElement",  #600 (line in Coconut source)
    "formatNestedDataFrame",  #601 (line in Coconut source)
    "formatType",  #602 (line in Coconut source)
    "formatValue",  #603 (line in Coconut source)
    "fraction",  #604 (line in Coconut source)
    "fromColumns",  #605 (line in Coconut source)
    "getColumn",  #606 (line in Coconut source)
    "insertColumn",  #607 (line in Coconut source)
    "mixedFraction",  #608 (line in Coconut source)
    "mkColumn",  #609 (line in Coconut source)
    "NestedCustom",  #610 (line in Coconut source)
    "NestedDimensions",  #611 (line in Coconut source)
    "NestedFormat",  #612 (line in Coconut source)
    "NestedSchema",  #613 (line in Coconut source)
    "nestedSchema",  #614 (line in Coconut source)
    "noFooter",  #615 (line in Coconut source)
    "noTruncate",  #616 (line in Coconut source)
    "null",  #617 (line in Coconut source)
    "percent",  #618 (line in Coconut source)
    "renderWith",  #619 (line in Coconut source)
    "rows",  #620 (line in Coconut source)
    "scientific",  #621 (line in Coconut source)
    "showElement",  #622 (line in Coconut source)
    "significant",  #623 (line in Coconut source)
    "summarizeDataFrame",  #624 (line in Coconut source)
    "thousands",  #625 (line in Coconut source)
    "toCsv",  #626 (line in Coconut source)
    "toMarkdown",  #627 (line in Coconut source)
    "toMarkdownWith",  #628 (line in Coconut source)
    "toSeparated",  #629 (line in Coconut source)
    "toTextWith",  #630 (line in Coconut source)
    "TypedFormatter",  #631 (line in Coconut source)
    "unsafeGetColumn",  #632 (line in Coconut source)
    "withFloatFormat",  #633 (line in Coconut source)
    "withFooter",  #634 (line in Coconut source)
    "withIntFormat",  #635 (line in Coconut source)
    "withNestedFormat",  #636 (line in Coconut source)
    "withNullText", "_coconut_op_U7c_U7c_U7c"]  #637 (line in Coconut source)
