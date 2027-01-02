#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10b5cb6f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/IO/CSV.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.IO.CSV: data frames from and to text with separators.

Columns' types are found out from a sample of their values. Options say otherwise:

readCsvWithOpts(defaultReadOptions |> withRowLimit$(100) |> withColumnNames$(["a"]), path)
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


import re as _re  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.DataFrame.Errors import ColumnsNotFoundException  #13 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #14 (line in Coconut source)
from prelude.DataFrame.Internal.Column import ensureNullable  #14 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #14 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #15 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import fromColumns  #15 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import toSeparated  #15 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import MISSING  #16 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import parseAs  #16 (line in Coconut source)
from prelude.DataFrame.Internal.Types import Type  #17 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #17 (line in Coconut source)
from prelude.DataFrame.Internal.Types import typeName  #17 (line in Coconut source)
from prelude.DataFrame.Operations.Typing import EitherRead  #18 (line in Coconut source)
from prelude.DataFrame.Operations.Typing import MaybeRead  #18 (line in Coconut source)
from prelude.DataFrame.Operations.Typing import NoSafeRead  #18 (line in Coconut source)
from prelude.DataFrame.Operations.Typing import ParseOptions  #18 (line in Coconut source)
from prelude.DataFrame.Operations.Typing import SafeReadMode  #18 (line in Coconut source)
from prelude.DataFrame.Operations.Typing import effectiveSafeRead  #18 (line in Coconut source)
from prelude.DataFrame.Operations.Typing import parseCells  #18 (line in Coconut source)


class CsvParseError(ValueError):  #29 (line in Coconut source)
    """
    data CsvParseError
    -- text that isn't CSV
    """  #33 (line in Coconut source)


class CsvUnclosedQuote(CsvParseError):  #36 (line in Coconut source)
    """A quoted field that never ends."""  #37 (line in Coconut source)

    def __init__(self) -> None:  #39 (line in Coconut source)
        super().__init__("CsvUnclosedQuote")  #40 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #40 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)

class CsvRaggedRow(CsvParseError):  #43 (line in Coconut source)
    """A row with another number of fields than the header has."""  #44 (line in Coconut source)

    def __init__(self, row: int, expected: int, actual: int) -> None:  #46 (line in Coconut source)
        super().__init__(f"CsvRaggedRow {row} {expected} {actual}")  #47 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #47 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)

class InvalidReadOptions(ValueError):  #50 (line in Coconut source)
    """
    newtype InvalidReadOptions = InvalidReadOptions [Text]
    """  #53 (line in Coconut source)

    def __init__(self, problems: _coconut.typing.Sequence[str]) -> None:  #55 (line in Coconut source)
        super().__init__(  #56 (line in Coconut source)
            "\n".join(["Invalid ReadOptions:", *["  - " + x for x in problems]]))  #57 (line in Coconut source)


    # Options:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #56 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)

class _coconut_union_HeaderSpec(_coconut.union_base):  #64 (line in Coconut source)
    """
    data HeaderSpec = NoHeader | UseFirstRow | ProvideNames (NonEmpty Text)
    -- columns without a name are numbered
    """  #68 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoHeader], _coconut.typing.Type[UseFirstRow], _coconut.typing.Type[ProvideNames]], ...]]'  #64 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HeaderSpec]]'  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        _coconut_union_variants = ('NoHeader', 'UseFirstRow', 'ProvideNames')  #64 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HeaderSpec = _coconut.class_named(_coconut_py_str('HeaderSpec'))(_coconut_union_HeaderSpec)  #64 (line in Coconut source)
class NoHeader(_coconut_union_HeaderSpec, _coconut.collections.namedtuple("NoHeader", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

class UseFirstRow(_coconut_union_HeaderSpec, _coconut.collections.namedtuple("UseFirstRow", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

class ProvideNames(_coconut_union_HeaderSpec, _coconut.NamedTuple("ProvideNames", [("names", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('names',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        names: _coconut.typing.Sequence[str]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names',))  #71 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    HeaderSpec: _coconut.typing.TypeAlias = NoHeader | UseFirstRow | ProvideNames  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _coconut_union_HeaderSpec.__union_variants__ = (NoHeader, UseFirstRow, ProvideNames)  #64 (line in Coconut source)
    _coconut_union_HeaderSpec.__union__ = _coconut_union_HeaderSpec  #64 (line in Coconut source)
    HeaderSpec = _coconut_union_HeaderSpec  #64 (line in Coconut source)

class _coconut_union_TypeSpec(_coconut.union_base):  #74 (line in Coconut source)
    """
    data TypeSpec
        = InferFromSample Int | SpecifyTypes [(Text, SchemaType)] TypeSpec | NoInference
    """  #78 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[InferFromSample], _coconut.typing.Type[SpecifyTypes], _coconut.typing.Type[NoInference]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TypeSpec]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('InferFromSample', 'SpecifyTypes', 'NoInference')  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TypeSpec = _coconut.class_named(_coconut_py_str('TypeSpec'))(_coconut_union_TypeSpec)  #74 (line in Coconut source)
class InferFromSample(_coconut_union_TypeSpec, _coconut.NamedTuple("InferFromSample", [("size", 'int')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('size',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        size: int  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #79 (line in Coconut source)
class SpecifyTypes(_coconut_union_TypeSpec, _coconut.NamedTuple("SpecifyTypes", [("types", 'T.Mapping[str, Type]'), ("others", 'TypeSpec')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('types', 'others')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        types: T.Mapping[str, Type]  #80 (line in Coconut source)
        others: TypeSpec  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (types, others,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('types', 'others'))  #80 (line in Coconut source)
class NoInference(_coconut_union_TypeSpec, _coconut.collections.namedtuple("NoInference", ()), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ()  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)



if TYPE_CHECKING:  #74 (line in Coconut source)
    TypeSpec: _coconut.typing.TypeAlias = InferFromSample | SpecifyTypes | NoInference  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_TypeSpec.__union_variants__ = (InferFromSample, SpecifyTypes, NoInference)  #74 (line in Coconut source)
    _coconut_union_TypeSpec.__union__ = _coconut_union_TypeSpec  #74 (line in Coconut source)
    TypeSpec = _coconut_union_TypeSpec  #74 (line in Coconut source)

class _coconut_union_RaggedRowPolicy(_coconut.union_base):  #84 (line in Coconut source)
    """
    data RaggedRowPolicy = PadWithNull | Truncate | RaiseOnRagged
    """  #87 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PadWithNull], _coconut.typing.Type[Truncate], _coconut.typing.Type[RaiseOnRagged]], ...]]'  #84 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RaggedRowPolicy]]'  #84 (line in Coconut source)
    else:  #84 (line in Coconut source)
        _coconut_union_variants = ('PadWithNull', 'Truncate', 'RaiseOnRagged')  #84 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RaggedRowPolicy = _coconut.class_named(_coconut_py_str('RaggedRowPolicy'))(_coconut_union_RaggedRowPolicy)  #84 (line in Coconut source)
class PadWithNull(_coconut_union_RaggedRowPolicy, _coconut.collections.namedtuple("PadWithNull", ()), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ()  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

class Truncate(_coconut_union_RaggedRowPolicy, _coconut.collections.namedtuple("Truncate", ()), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ()  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)

class RaiseOnRagged(_coconut_union_RaggedRowPolicy, _coconut.collections.namedtuple("RaiseOnRagged", ()), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ()  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)



if TYPE_CHECKING:  #84 (line in Coconut source)
    RaggedRowPolicy: _coconut.typing.TypeAlias = PadWithNull | Truncate | RaiseOnRagged  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _coconut_union_RaggedRowPolicy.__union_variants__ = (PadWithNull, Truncate, RaiseOnRagged)  #84 (line in Coconut source)
    _coconut_union_RaggedRowPolicy.__union__ = _coconut_union_RaggedRowPolicy  #84 (line in Coconut source)
    RaggedRowPolicy = _coconut_union_RaggedRowPolicy  #84 (line in Coconut source)

class _coconut_union_UnclosedQuotePolicy(_coconut.union_base):  #93 (line in Coconut source)
    """
    data UnclosedQuotePolicy = RaiseOnUnclosedQuote | BestEffort
    -- BestEffort drops what comes after the quote
    """  #97 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    if TYPE_CHECKING:  #93 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RaiseOnUnclosedQuote], _coconut.typing.Type[BestEffort]], ...]]'  #93 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UnclosedQuotePolicy]]'  #93 (line in Coconut source)
    else:  #93 (line in Coconut source)
        _coconut_union_variants = ('RaiseOnUnclosedQuote', 'BestEffort')  #93 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_UnclosedQuotePolicy = _coconut.class_named(_coconut_py_str('UnclosedQuotePolicy'))(_coconut_union_UnclosedQuotePolicy)  #93 (line in Coconut source)
class RaiseOnUnclosedQuote(_coconut_union_UnclosedQuotePolicy, _coconut.collections.namedtuple("RaiseOnUnclosedQuote", ()), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ()  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)

class BestEffort(_coconut_union_UnclosedQuotePolicy, _coconut.collections.namedtuple("BestEffort", ()), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ()  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)



if TYPE_CHECKING:  #93 (line in Coconut source)
    UnclosedQuotePolicy: _coconut.typing.TypeAlias = RaiseOnUnclosedQuote | BestEffort  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    _coconut_union_UnclosedQuotePolicy.__union_variants__ = (RaiseOnUnclosedQuote, BestEffort)  #93 (line in Coconut source)
    _coconut_union_UnclosedQuotePolicy.__union__ = _coconut_union_UnclosedQuotePolicy  #93 (line in Coconut source)
    UnclosedQuotePolicy = _coconut_union_UnclosedQuotePolicy  #93 (line in Coconut source)

class ReadOptions(_coconut.NamedTuple("ReadOptions", [("headerSpec", 'HeaderSpec'), ("typeSpec", 'TypeSpec'), ("safeRead", 'SafeReadMode'), ("safeReadOverrides", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, SafeReadMode])]'), ("dateFormat", 'str'), ("columnSeparator", 'str'), ("numRowsToRead", 'Maybe[int]'), ("readColumns", 'Maybe[_coconut.typing.Sequence[str]]'), ("missingIndicators", 'T.AbstractSet[str]'), ("onRaggedRow", 'RaggedRowPolicy'), ("onUnclosedQuote", 'UnclosedQuotePolicy'), ("trimUnquoted", 'bool')])):  #102 (line in Coconut source)
    """
    data ReadOptions
    """  #118 (line in Coconut source)


    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('headerSpec', 'typeSpec', 'safeRead', 'safeReadOverrides', 'dateFormat', 'columnSeparator', 'numRowsToRead', 'readColumns', 'missingIndicators', 'onRaggedRow', 'onUnclosedQuote', 'trimUnquoted')  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        headerSpec: HeaderSpec  #102 (line in Coconut source)
        typeSpec: TypeSpec  #102 (line in Coconut source)
        safeRead: SafeReadMode  #102 (line in Coconut source)
        safeReadOverrides: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, SafeReadMode])]  #102 (line in Coconut source)
        dateFormat: str  #102 (line in Coconut source)
        columnSeparator: str  #102 (line in Coconut source)
        numRowsToRead: Maybe[int]  #102 (line in Coconut source)
        readColumns: Maybe[_coconut.typing.Sequence[str]]  #102 (line in Coconut source)
        missingIndicators: T.AbstractSet[str]  #102 (line in Coconut source)
        onRaggedRow: RaggedRowPolicy  #102 (line in Coconut source)
        onUnclosedQuote: UnclosedQuotePolicy  #102 (line in Coconut source)
        trimUnquoted: bool  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headerSpec, typeSpec, safeRead, safeReadOverrides, dateFormat, columnSeparator, numRowsToRead, readColumns, missingIndicators, onRaggedRow, onUnclosedQuote, trimUnquoted,) = _coconut.data_field_getters(12)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    def __new__(cls,  #102 (line in Coconut source)
        headerSpec: HeaderSpec=UseFirstRow(),  #103 (line in Coconut source)
        typeSpec: TypeSpec=InferFromSample(100),  #104 (line in Coconut source)
        safeRead: SafeReadMode=NoSafeRead(),  #105 (line in Coconut source)
        safeReadOverrides: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, SafeReadMode])]=(),  #106 (line in Coconut source)
        dateFormat: str="%Y-%m-%d",  #107 (line in Coconut source)
        columnSeparator: str=",",  #108 (line in Coconut source)
        numRowsToRead: Maybe[int]=nothing,  #109 (line in Coconut source)
        readColumns: Maybe[_coconut.typing.Sequence[str]]=nothing,  #110 (line in Coconut source)
        missingIndicators: T.AbstractSet[str]=MISSING,  #111 (line in Coconut source)
        onRaggedRow: RaggedRowPolicy=PadWithNull(),  #112 (line in Coconut source)
        onUnclosedQuote: UnclosedQuotePolicy=RaiseOnUnclosedQuote(),  #113 (line in Coconut source)
        trimUnquoted: bool=False):  #114 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (headerSpec, typeSpec, safeRead, safeReadOverrides, dateFormat, columnSeparator, numRowsToRead, readColumns, missingIndicators, onRaggedRow, onUnclosedQuote, trimUnquoted))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11]}  #102 (line in Coconut source)
        _field_defaults = {"headerSpec": __new__.__defaults__[0], "typeSpec": __new__.__defaults__[1], "safeRead": __new__.__defaults__[2], "safeReadOverrides": __new__.__defaults__[3], "dateFormat": __new__.__defaults__[4], "columnSeparator": __new__.__defaults__[5], "numRowsToRead": __new__.__defaults__[6], "readColumns": __new__.__defaults__[7], "missingIndicators": __new__.__defaults__[8], "onRaggedRow": __new__.__defaults__[9], "onUnclosedQuote": __new__.__defaults__[10], "trimUnquoted": __new__.__defaults__[11]}  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headerSpec', 'typeSpec', 'safeRead', 'safeReadOverrides', 'dateFormat', 'columnSeparator', 'numRowsToRead', 'readColumns', 'missingIndicators', 'onRaggedRow', 'onUnclosedQuote', 'trimUnquoted'))  #102 (line in Coconut source)

defaultReadOptions: ReadOptions = ReadOptions()  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)

commaSeparator: str = ","  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
tabSeparator: str = "\t"  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
pipeSeparator: str = "|"  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
semicolonSeparator: str = ";"  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)
spaceSeparator: str = " "  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)

if TYPE_CHECKING:  #129 (line in Coconut source)
    Schema = _coconut.TypeAliasType("Schema", 'T.Mapping[str, Type]')  # type: _coconut.typing.TypeAlias  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    Schema = _coconut_type_alias('Schema', 'T.Mapping[str, Type]', _coconut.globals())  #129 (line in Coconut source)



@_coconut_tco  #132 (line in Coconut source)
def withSchema(schema: Schema, options: ReadOptions) -> ReadOptions:  #132 (line in Coconut source)
    """
    withSchema :: Schema -> ReadOptions -> ReadOptions
    -- where a schema is a mapping from columns' names to their types
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(typeSpec=SpecifyTypes(schema, options.typeSpec))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSchema)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def schemaReadOptions(schema: Schema) -> ReadOptions:  #140 (line in Coconut source)
    """
    schemaReadOptions :: Schema -> ReadOptions
    -- which reads only the schema's columns
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(withSchema(schema, defaultReadOptions)._replace)(readColumns=Just(tuple(schema)))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(schemaReadOptions)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def withColumnNames(names: _coconut.typing.Sequence[str], options: ReadOptions) -> ReadOptions:  #148 (line in Coconut source)
    """
    withColumnNames
        :: [Text] -> ReadOptions -> Either InvalidReadOptions ReadOptions
    -- reads only these. What's wrong with them is raised
    """  #153 (line in Coconut source)
    repeated = [name for name in dict.fromkeys(names) if list(names).count(name) > 1]  #154 (line in Coconut source)
    if not names:  #155 (line in Coconut source)
        raise InvalidReadOptions([  #156 (line in Coconut source)
            "readColumns is an empty selection; omit it to read every column",])  #157 (line in Coconut source)
    if repeated:  #159 (line in Coconut source)
        raise InvalidReadOptions([  #160 (line in Coconut source)
            f"readColumns names {', '.join(repeated)} more than once",])  #161 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(readColumns=Just(tuple(names)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withColumnNames)  #148 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def withSeparator(separator: str, options: ReadOptions) -> ReadOptions:  #166 (line in Coconut source)
    """
    withSeparator :: Separator -> ReadOptions -> ReadOptions
    """  #169 (line in Coconut source)
    if len(separator) != 1 or separator in '"\n\r':  #170 (line in Coconut source)
        raise InvalidReadOptions([  #171 (line in Coconut source)
            f"columnSeparator is {show(separator)}, which cannot delimit fields",])  #172 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(columnSeparator=separator)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeparator)  #166 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def withRowLimit(n: int, options: ReadOptions) -> ReadOptions:  #177 (line in Coconut source)
    """
    withRowLimit :: Natural -> ReadOptions -> ReadOptions
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(numRowsToRead=Just(n))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRowLimit)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def withHeaderNames(names: _coconut.typing.Sequence[str], options: ReadOptions) -> ReadOptions:  #184 (line in Coconut source)
    """
    withHeaderNames :: [Text] -> ReadOptions -> ReadOptions
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(headerSpec=ProvideNames(tuple(names)) if names else NoHeader())  #188 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHeaderNames)  #184 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def decodeSeparated(options: ReadOptions, content: _coconut.typing.Union[bytes, str]) -> DataFrame:  #194 (line in Coconut source)
    """
    decodeSeparated :: ReadOptions -> ByteString -> IO DataFrame
    -- raises a CsvParseError, if it has to
    """  #198 (line in Coconut source)
    text = content.decode("utf-8", "replace") if (_coconut.isinstance)(content, bytes) else content  #199 (line in Coconut source)
    rows = list(_rows(options, text.removeprefix("\ufeff")))  #200 (line in Coconut source)
    if not rows:  #201 (line in Coconut source)
        return _coconut_tail_call_of(fromColumns)([("", fromList([], Maybe[str])),] if text else [])  #202 (line in Coconut source)
    names, body = _header(options.headerSpec, rows)  #203 (line in Coconut source)
    limited = (  #204 (line in Coconut source)
        body[:options.numRowsToRead.x]  #205 (line in Coconut source)
        if (isinstance)(options.numRowsToRead, Just)  #206 (line in Coconut source)
        else body)  #207 (line in Coconut source)
    if (_coconut.isinstance)(options.onRaggedRow, RaiseOnRagged):  #209 (line in Coconut source)
        consume(map(_coconut_partial(_checked, len(names)), count(1), limited))  #210 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([(  #211 (line in Coconut source)
            name,  #213 (line in Coconut source)
            _column(  #214 (line in Coconut source)
                options, name, [row[i] if i < len(row) else None for row in limited]))  #215 (line in Coconut source)
        for name, i in _selected(options.readColumns, names)])  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeSeparated)  #194 (line in Coconut source)


def _rows(options: ReadOptions, text: str) -> _coconut.typing.Iterable[_coconut.typing.Sequence[str]]:  #222 (line in Coconut source)
    """Each row's fields, without rows that have nothing in them."""  #223 (line in Coconut source)
    separator = _re.escape(options.columnSeparator)  #224 (line in Coconut source)
    field = _re.compile(  #225 (line in Coconut source)
        fr'([^"{separator}\n]*(?:"[^"]*"[^"{separator}\n]*)*)({separator}|\n|\Z)')  #226 (line in Coconut source)
    fields = list(_fields(options, field, text))  #228 (line in Coconut source)
    ends = [i for i, (_, end) in enumerate(fields) if end != options.columnSeparator]  #229 (line in Coconut source)
    return (  #230 (line in Coconut source)
        [_value(options, raw) for raw, _ in row]  #231 (line in Coconut source)
        for row in (  #232 (line in Coconut source)
            fields[start + 1:end + 1] for start, end in zip([-1, *ends], ends))  #233 (line in Coconut source)
        if len(row) > 1 or row[0][0].strip("\r"))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #222 (line in Coconut source)


def _fields(options: ReadOptions, field: T.Pattern[str], text: str) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]:  #239 (line in Coconut source)
    """Every field as it's written, and what's after it."""  #240 (line in Coconut source)
    return ((  #241 (line in Coconut source)
            found[1].rstrip("\r") if found[2] != options.columnSeparator else found[1],  #243 (line in Coconut source)
            found[2])  #244 (line in Coconut source)
        for found in unfold(_coconut_partial(_next_field, options, field, text), 0))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #239 (line in Coconut source)


def _next_field(  #250 (line in Coconut source)
    options: ReadOptions,  #251 (line in Coconut source)
    field: T.Pattern[str],  #252 (line in Coconut source)
    text: str,  #253 (line in Coconut source)
    start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Match[str], int])]:  #254 (line in Coconut source)
    if start > len(text):  #256 (line in Coconut source)
        return None  #257 (line in Coconut source)
    found = field.match(text, start)  #258 (line in Coconut source)
    if found is not None:  #259 (line in Coconut source)
        # (the text's end is found once)
        return (found, found.end() if found[2] else len(text) + 1)  #261 (line in Coconut source)
    if (_coconut.isinstance)(options.onUnclosedQuote, RaiseOnUnclosedQuote):  #262 (line in Coconut source)
        raise CsvUnclosedQuote()  #263 (line in Coconut source)
    return None  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_field)  #250 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def _value(options: ReadOptions, raw: str) -> str:  #267 (line in Coconut source)
    """A field without its quotes."""  #268 (line in Coconut source)
    if len(raw) > 1 and raw[0] == raw[-1] == '"':  #270 (line in Coconut source)
        return _coconut_tail_call_of(raw[1:-1].replace)('""', '"')  #270 (line in Coconut source)
    if options.trimUnquoted:  #271 (line in Coconut source)
        return _coconut_tail_call_of(raw.strip)()  #271 (line in Coconut source)
    return raw  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #267 (line in Coconut source)


if TYPE_CHECKING:  #276 (line in Coconut source)
    def _header(spec: HeaderSpec, rows: _coconut.typing.Sequence[_coconut.typing.Sequence[str]]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[_coconut.typing.Sequence[str]]]):  #276 (line in Coconut source)
        """The columns' names, and the rows after them."""  #276 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #276 (line in Coconut source)
            if _coconut.isinstance(spec, UseFirstRow) or _coconut.isinstance(spec, NoHeader) or _coconut.isinstance(spec, ProvideNames):  #276 (line in Coconut source)
                pass  #276 (line in Coconut source)
            else:  #276 (line in Coconut source)
                _coconut.match_must_be_total(spec)  #276 (line in Coconut source)
        if _coconut.isinstance(spec, UseFirstRow):  #279 (line in Coconut source)
            return ([x.strip() for x in rows[0]], rows[1:])  #279 (line in Coconut source)
        if _coconut.isinstance(spec, NoHeader):  #280 (line in Coconut source)
            return (list(_coconut.map(str, range(len(rows[0])))), rows)  #280 (line in Coconut source)
        if _coconut.isinstance(spec, ProvideNames):  #281 (line in Coconut source)
            names = spec.names  #281 (line in Coconut source)
            return ([*names, *map(str, range(len(names), len(rows[0])))], rows)  #282 (line in Coconut source)


        raise _coconut.NotImplementedError  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    @_coconut_match_params('1 spec, rows', {"spec": 'HeaderSpec', "rows": '_coconut.typing.Sequence[_coconut.typing.Sequence[str]]', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[_coconut.typing.Sequence[str]]])'})  #276 (line in Coconut source)
    def _header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)
        """The columns' names, and the rows after them."""  #276 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #276 (line in Coconut source)
        if not _coconut_match_check_0:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rows" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rows")  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UseFirstRow):  #279 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is UseFirstRow and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, UseFirstRow, 'UseFirstRow', 0)  #279 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_1  #279 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #279 (line in Coconut source)

                return ([x.strip() for x in rows[0]], rows[1:])  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rows" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rows")  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, NoHeader):  #280 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is NoHeader and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, NoHeader, 'NoHeader', 0)  #280 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_4  #280 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #280 (line in Coconut source)

                return (list(_coconut.map(str, range(len(rows[0])))), rows)  #280 (line in Coconut source)

        if not _coconut_match_check_0:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rows" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rows")  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ProvideNames):  #281 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ProvideNames and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, ProvideNames, 'ProvideNames', 1)  #281 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_7  #281 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #281 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_8[0]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)
                names = _coconut_match_set_name_names  #281 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #281 (line in Coconut source)

                return ([*names, *map(str, range(len(names), len(rows[0])))], rows)  #282 (line in Coconut source)



        if _coconut_match_check_0 is False:  #276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _header', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)




def _checked(n: int, i: int, row: _coconut.typing.Sequence[str]) -> None:  #285 (line in Coconut source)
    if len(row) != n:  #286 (line in Coconut source)
        raise CsvRaggedRow(i, n, len(row))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #285 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    def _selected(selection: Maybe[_coconut.typing.Sequence[str]], names: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, int])]:  #290 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #290 (line in Coconut source)
            if _coconut.isinstance(selection, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(selection, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #290 (line in Coconut source)
                pass  #290 (line in Coconut source)
            else:  #290 (line in Coconut source)
                _coconut.match_must_be_total(selection)  #290 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #292 (line in Coconut source)
        if _coconut.is_instance(selection, _coconut_case_instance_0):  #292 (line in Coconut source)
            return [(name, i) for i, name in enumerate(names)]  #292 (line in Coconut source)
        if _coconut.isinstance(selection, Just):  #293 (line in Coconut source)
            chosen = _coconut.data_fields_tuple(_coconut.fields_of(Just)(selection))[0]  #293 (line in Coconut source)
            places = {name: i for i, name in enumerate(names)}  #294 (line in Coconut source)
            missing = [name for name in chosen if name not in places]  #295 (line in Coconut source)
            if missing:  #296 (line in Coconut source)
                raise ColumnsNotFoundException(missing, "readCsvWithOpts", list(names))  #297 (line in Coconut source)
            return [(name, places[name]) for name in chosen]  #298 (line in Coconut source)


        raise _coconut.NotImplementedError  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    @_coconut_match_params('1 selection, names', {"selection": 'Maybe[_coconut.typing.Sequence[str]]', "names": '_coconut.typing.Sequence[str]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, int])]'})  #290 (line in Coconut source)
    def _selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #290 (line in Coconut source)
        if not _coconut_match_check_1:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #292 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_10  #292 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_1 = True  #292 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #292 (line in Coconut source)
                        _coconut_match_check_1 = None  #292 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #292 (line in Coconut source)
            if _coconut_match_check_1:  #292 (line in Coconut source)
                names = _coconut_match_set_name_names  #292 (line in Coconut source)

                return [(name, i) for i, name in enumerate(names)]  #292 (line in Coconut source)

        if not _coconut_match_check_1:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #293 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #293 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_13  #293 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_chosen = _coconut_match_temp_14[0]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_1 = True  #293 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #293 (line in Coconut source)
                        _coconut_match_check_1 = None  #293 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Just, 'Just', 1, ())  #293 (line in Coconut source)
            if _coconut_match_check_1:  #293 (line in Coconut source)
                chosen = _coconut_match_set_name_chosen  #293 (line in Coconut source)
                names = _coconut_match_set_name_names  #293 (line in Coconut source)

                places = {name: i for i, name in enumerate(names)}  #294 (line in Coconut source)
                missing = [name for name in chosen if name not in places]  #295 (line in Coconut source)
                if missing:  #296 (line in Coconut source)
                    raise ColumnsNotFoundException(missing, "readCsvWithOpts", list(names))  #297 (line in Coconut source)
                return [(name, places[name]) for name in chosen]  #298 (line in Coconut source)



        if not _coconut_match_check_1:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _selected', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #290 (line in Coconut source)




@_coconut_tco  #301 (line in Coconut source)
def _column(options: ReadOptions, name: str, cells: _coconut.typing.Sequence[_coconut.typing.Optional[str]]) -> Column:  #301 (line in Coconut source)
    return _coconut_tail_call_of(_typed)(  #302 (line in Coconut source)
        options,  #303 (line in Coconut source)
        effectiveSafeRead(options.safeRead, options.safeReadOverrides, name),  #304 (line in Coconut source)
        options.typeSpec,  #305 (line in Coconut source)
        name,  #306 (line in Coconut source)
        cells)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #301 (line in Coconut source)


if TYPE_CHECKING:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def _typed(options: ReadOptions, mode: SafeReadMode, spec: TypeSpec, name: str, cells: _coconut.typing.Sequence[_coconut.typing.Optional[str]]) -> Column:  #311 (line in Coconut source)
        """A column as its type spec has it."""  #311 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #311 (line in Coconut source)
            if _coconut.isinstance(spec, SpecifyTypes) or _coconut.isinstance(spec, NoInference) or _coconut.isinstance(spec, InferFromSample):  #311 (line in Coconut source)
                pass  #311 (line in Coconut source)
            else:  #311 (line in Coconut source)
                _coconut.match_must_be_total(spec)  #311 (line in Coconut source)
        if _coconut.isinstance(spec, SpecifyTypes):  #320 (line in Coconut source)
            types = spec.types  #320 (line in Coconut source)
            others = spec.others  #320 (line in Coconut source)
            return (_specified(options, mode, types[name], name, cells) if name in types  #321 (line in Coconut source)
                else _typed(options, mode, others, name, cells))  #322 (line in Coconut source)
        if _coconut.isinstance(spec, NoInference):  #324 (line in Coconut source)
            return _specified(options, mode, str, name, cells)  #325 (line in Coconut source)
        if _coconut.isinstance(spec, InferFromSample):  #326 (line in Coconut source)
            n = spec.size  #326 (line in Coconut source)
            return parseCells(  #326 (line in Coconut source)
                ParseOptions(sampleSize=n, parseSafe=mode, parseDateFormat=options.dateFormat),  #327 (line in Coconut source)
                options.missingIndicators.__contains__,  #328 (line in Coconut source)
                # (a field that isn't there is missing, whatever the indicators are)
                [_absent(options) if x is None else x for x in cells])  #330 (line in Coconut source)


        raise _coconut.NotImplementedError  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('3 options, mode, spec, name, cells', {"options": 'ReadOptions', "mode": 'SafeReadMode', "spec": 'TypeSpec', "name": 'str', "cells": '_coconut.typing.Sequence[_coconut.typing.Optional[str]]', "return": 'Column'})  #311 (line in Coconut source)
    def _typed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        """A column as its type spec has it."""  #311 (line in Coconut source)
        while True:  #311 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #311 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
            if not _coconut_match_check_2:  #320 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #320 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("options" not in _coconut_match_kwargs) and ("mode" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("cells" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #320 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_args[1]  #320 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2]  #320 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #320 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("cells")  #320 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, SpecifyTypes):  #320 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is SpecifyTypes and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, SpecifyTypes, 'SpecifyTypes', 2)  #320 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_16  #320 (line in Coconut source)
                        _coconut_match_set_name_cells = _coconut_match_temp_17  #320 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #320 (line in Coconut source)
                            _coconut_match_set_name_types = _coconut_match_temp_18[0]  #320 (line in Coconut source)
                            _coconut_match_set_name_others = _coconut_match_temp_18[1]  #320 (line in Coconut source)
                            if not _coconut_match_kwargs:  #320 (line in Coconut source)
                                _coconut_match_check_2 = True  #320 (line in Coconut source)
                if _coconut_match_check_2:  #320 (line in Coconut source)
                    options = _coconut_match_set_name_options  #320 (line in Coconut source)
                    mode = _coconut_match_set_name_mode  #320 (line in Coconut source)
                    types = _coconut_match_set_name_types  #320 (line in Coconut source)
                    others = _coconut_match_set_name_others  #320 (line in Coconut source)
                    name = _coconut_match_set_name_name  #320 (line in Coconut source)
                    cells = _coconut_match_set_name_cells  #320 (line in Coconut source)

                    if name in types:  #321 (line in Coconut source)
                        return _coconut_tail_call_of(_specified)(options, mode, types[name], name, cells)  #321 (line in Coconut source)
                    try:  #322 (line in Coconut source)
                        _coconut_tre_check_0 = _typed is _coconut_recursive_func_0  #322 (line in Coconut source)
                    except _coconut.NameError:  #322 (line in Coconut source)
                        _coconut_tre_check_0 = False  #322 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #322 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (options, mode, others, name, cells,), {}  #320 (line in Coconut source)
                        continue  #320 (line in Coconut source)
                    else:  #322 (line in Coconut source)
                        return _coconut_tail_call_of(_typed)(options, mode, others, name, cells)  #322 (line in Coconut source)


            if not _coconut_match_check_2:  #324 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #324 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("options" not in _coconut_match_kwargs) and ("mode" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("cells" in _coconut_match_kwargs)):  #324 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #324 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_args[1]  #324 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2]  #324 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #324 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("cells")  #324 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, NoInference):  #324 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is NoInference and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, NoInference, 'NoInference', 0)  #324 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20  #324 (line in Coconut source)
                        _coconut_match_set_name_cells = _coconut_match_temp_21  #324 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #324 (line in Coconut source)
                            if not _coconut_match_kwargs:  #324 (line in Coconut source)
                                _coconut_match_check_2 = True  #324 (line in Coconut source)
                if _coconut_match_check_2:  #324 (line in Coconut source)
                    options = _coconut_match_set_name_options  #324 (line in Coconut source)
                    mode = _coconut_match_set_name_mode  #324 (line in Coconut source)
                    name = _coconut_match_set_name_name  #324 (line in Coconut source)
                    cells = _coconut_match_set_name_cells  #324 (line in Coconut source)

                    return _coconut_tail_call_of(_specified)(options, mode, str, name, cells)  #325 (line in Coconut source)

            if not _coconut_match_check_2:  #326 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #326 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("options" not in _coconut_match_kwargs) and ("mode" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("cells" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #326 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_args[1]  #326 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[2]  #326 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("cells")  #326 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, InferFromSample):  #326 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is InferFromSample and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, InferFromSample, 'InferFromSample', 1)  #326 (line in Coconut source)
                        _coconut_match_set_name_cells = _coconut_match_temp_24  #326 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #326 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_25[0]  #326 (line in Coconut source)
                            if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                _coconut_match_check_2 = True  #326 (line in Coconut source)
                if _coconut_match_check_2:  #326 (line in Coconut source)
                    options = _coconut_match_set_name_options  #326 (line in Coconut source)
                    mode = _coconut_match_set_name_mode  #326 (line in Coconut source)
                    n = _coconut_match_set_name_n  #326 (line in Coconut source)
                    cells = _coconut_match_set_name_cells  #326 (line in Coconut source)

                    return _coconut_tail_call_of(parseCells)(  #326 (line in Coconut source)
                        ParseOptions(sampleSize=n, parseSafe=mode, parseDateFormat=options.dateFormat),  #327 (line in Coconut source)
                        options.missingIndicators.__contains__,  #328 (line in Coconut source)
                        [_absent(options) if x is None else x for x in cells])  #330 (line in Coconut source)



            if _coconut_match_check_2 is False:  #311 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _typed', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
            return None  #311 (line in Coconut source)

    _coconut_recursive_func_0 = _typed  #311 (line in Coconut source)



def _absent(options: ReadOptions) -> str:  #334 (line in Coconut source)
    return ("" if (isinstance)(options.safeRead, EitherRead) or "" in options.missingIndicators  #335 (line in Coconut source)
        else next(iter(options.missingIndicators), ""))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_absent)  #334 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _specified(  #340 (line in Coconut source)
    options: ReadOptions,  #341 (line in Coconut source)
    mode: SafeReadMode,  #342 (line in Coconut source)
    tp: Type,  #343 (line in Coconut source)
    name: str,  #344 (line in Coconut source)
    cells: _coconut.typing.Sequence[_coconut.typing.Optional[str]]  #345 (line in Coconut source)
    ) -> Column:  #346 (line in Coconut source)
    """A column of a type that was asked for."""  #347 (line in Coconut source)
    wanted = baseType(tp)  #348 (line in Coconut source)
    found: T.List[T.Any] = [  #349 (line in Coconut source)
        nothing if x is None or x in options.missingIndicators  #350 (line in Coconut source)
        else _parsed(mode, wanted, name, i, x)  #351 (line in Coconut source)
        for i, x in enumerate(cells)]  #352 (line in Coconut source)
    column = (  #354 (line in Coconut source)
        fromList(found, Maybe[wanted]) if nothing in found  #355 (line in Coconut source)
        else fromList([x.x for x in found], wanted))  #356 (line in Coconut source)
    if (isinstance)(mode, MaybeRead) or tp != wanted:  #359 (line in Coconut source)
        return _coconut_tail_call_of(ensureNullable)(column)  #359 (line in Coconut source)
    return column  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_specified)  #340 (line in Coconut source)


if TYPE_CHECKING:  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    def _parsed(mode: SafeReadMode, tp: Type, name: str, row: int, text: str) -> Maybe[T.Any]:  #363 (line in Coconut source)

        found = parseAs(tp, text)  #366 (line in Coconut source)
        return (  #367 (line in Coconut source)
            found if (isinstance)(found, Just) or not (isinstance)(mode, NoSafeRead)  #368 (line in Coconut source)
            else error(  #369 (line in Coconut source)
                f"readCsv: column {show(name)}, row {row}: {show(text)} does not parse "  #370 (line in Coconut source)
                + f"as {typeName(tp)}"))  #371 (line in Coconut source)


else:  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    @_coconut_match_params('0 mode, tp, name, row, text', {"mode": 'SafeReadMode', "tp": 'Type', "name": 'str', "row": 'int', "text": 'str', "return": 'Maybe[T.Any]'})  #363 (line in Coconut source)
    def _parsed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #363 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #363 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
        if not _coconut_match_check_3:  #365 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("mode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("row" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("text" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("mode")  #365 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #365 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #365 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("row")  #365 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("text")  #365 (line in Coconut source)
                _coconut_match_set_name_mode = _coconut_match_temp_26  #365 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_27  #365 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_28  #365 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_match_temp_29  #365 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_30  #365 (line in Coconut source)
                if not _coconut_match_kwargs:  #365 (line in Coconut source)
                    _coconut_match_check_3 = True  #365 (line in Coconut source)
            if _coconut_match_check_3:  #365 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #365 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #365 (line in Coconut source)
                name = _coconut_match_set_name_name  #365 (line in Coconut source)
                row = _coconut_match_set_name_row  #365 (line in Coconut source)
                text = _coconut_match_set_name_text  #365 (line in Coconut source)

                found = parseAs(tp, text)  #366 (line in Coconut source)
                if (isinstance)(found, Just) or not (isinstance)(mode, NoSafeRead):  #368 (line in Coconut source)
                    return found  #368 (line in Coconut source)
                return _coconut_tail_call_of(error)(  #369 (line in Coconut source)
                        f"readCsv: column {show(name)}, row {row}: {show(text)} does not parse "  #370 (line in Coconut source)
                        + f"as {typeName(tp)}")  #371 (line in Coconut source)



        if _coconut_match_check_3 is False:  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parsed', _coconut_match_args, _coconut_match_kwargs)  #363 (line in Coconut source)




@_coconut_tco  #376 (line in Coconut source)
def readCsv(path: str) -> IO[DataFrame]:  #376 (line in Coconut source)
    """
    readCsv, readTsv :: FilePath -> IO DataFrame
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(readSeparated)(defaultReadOptions, path)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCsv)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def readTsv(path: str) -> IO[DataFrame]:  #383 (line in Coconut source)
    return _coconut_tail_call_of(readSeparated)(withSeparator(tabSeparator, defaultReadOptions), path)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTsv)  #383 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def readSeparated(options: ReadOptions, path: str) -> IO[DataFrame]:  #387 (line in Coconut source)
    """
    readSeparated, readCsvWithOpts :: ReadOptions -> FilePath -> IO DataFrame
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decodeSeparated(options, _bytes_of(path)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSeparated)  #387 (line in Coconut source)


readCsvWithOpts = readSeparated  #394 (line in Coconut source)


def _bytes_of(path: str) -> bytes:  #397 (line in Coconut source)
    with open(path, "rb") as file:  #398 (line in Coconut source)
        return file.read()  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes_of)  #397 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def readCsvWithSchema(schema: Schema, path: str) -> IO[DataFrame]:  #402 (line in Coconut source)
    """
    readCsvWithSchema :: Schema -> FilePath -> IO DataFrame
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(readSeparated)(withSchema(schema, defaultReadOptions), path)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCsvWithSchema)  #402 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def decodeCsv(content: _coconut.typing.Union[bytes, str]) -> DataFrame:  #409 (line in Coconut source)
    """
    decodeCsv :: ByteString -> IO DataFrame
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(decodeSeparated)(defaultReadOptions, content)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeCsv)  #409 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def fromCsv(text: str) -> Either[str, DataFrame]:  #416 (line in Coconut source)
    """
    fromCsv :: String -> IO (Either String DataFrame)
    """  #419 (line in Coconut source)
    try:  #420 (line in Coconut source)
        return Right(decodeCsv(text))  #421 (line in Coconut source)
    except CsvParseError as err:  #422 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #423 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCsv)  #416 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def writeCsv(path: str, df: DataFrame) -> IO[None]:  #429 (line in Coconut source)
    """
    writeCsv, writeTsv :: FilePath -> DataFrame -> IO ()
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(writeSeparated)(",", path, df)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeCsv)  #429 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def writeTsv(path: str, df: DataFrame) -> IO[None]:  #436 (line in Coconut source)
    return _coconut_tail_call_of(writeSeparated)("\t", path, df)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTsv)  #436 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def writeSeparated(separator: str, path: str, df: DataFrame) -> IO[None]:  #439 (line in Coconut source)
    """
    writeSeparated :: Char -> FilePath -> DataFrame -> IO ()
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(path, toSeparated(separator, df)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeSeparated)  #439 (line in Coconut source)


def _write(path: str, text: str) -> None:  #446 (line in Coconut source)
    with open(path, "w", encoding="utf-8", newline="") as file:  #447 (line in Coconut source)
        file.write(text)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #446 (line in Coconut source)


__all__ = [  #451 (line in Coconut source)
    "BestEffort",  #452 (line in Coconut source)
    "commaSeparator",  #453 (line in Coconut source)
    "CsvParseError",  #454 (line in Coconut source)
    "CsvRaggedRow",  #455 (line in Coconut source)
    "CsvUnclosedQuote",  #456 (line in Coconut source)
    "decodeCsv",  #457 (line in Coconut source)
    "decodeSeparated",  #458 (line in Coconut source)
    "defaultReadOptions",  #459 (line in Coconut source)
    "fromCsv",  #460 (line in Coconut source)
    "HeaderSpec",  #461 (line in Coconut source)
    "InferFromSample",  #462 (line in Coconut source)
    "InvalidReadOptions",  #463 (line in Coconut source)
    "NoHeader",  #464 (line in Coconut source)
    "NoInference",  #465 (line in Coconut source)
    "PadWithNull",  #466 (line in Coconut source)
    "pipeSeparator",  #467 (line in Coconut source)
    "ProvideNames",  #468 (line in Coconut source)
    "RaggedRowPolicy",  #469 (line in Coconut source)
    "RaiseOnRagged",  #470 (line in Coconut source)
    "RaiseOnUnclosedQuote",  #471 (line in Coconut source)
    "readCsv",  #472 (line in Coconut source)
    "readCsvWithOpts",  #473 (line in Coconut source)
    "readCsvWithSchema",  #474 (line in Coconut source)
    "ReadOptions",  #475 (line in Coconut source)
    "readSeparated",  #476 (line in Coconut source)
    "readTsv",  #477 (line in Coconut source)
    "Schema",  #478 (line in Coconut source)
    "schemaReadOptions",  #479 (line in Coconut source)
    "semicolonSeparator",  #480 (line in Coconut source)
    "spaceSeparator",  #481 (line in Coconut source)
    "SpecifyTypes",  #482 (line in Coconut source)
    "tabSeparator",  #483 (line in Coconut source)
    "Truncate",  #484 (line in Coconut source)
    "TypeSpec",  #485 (line in Coconut source)
    "UnclosedQuotePolicy",  #486 (line in Coconut source)
    "UseFirstRow",  #487 (line in Coconut source)
    "withColumnNames",  #488 (line in Coconut source)
    "withHeaderNames",  #489 (line in Coconut source)
    "withRowLimit",  #490 (line in Coconut source)
    "withSchema",  #491 (line in Coconut source)
    "withSeparator",  #492 (line in Coconut source)
    "writeCsv",  #493 (line in Coconut source)
    "writeSeparated",  #494 (line in Coconut source)
    "writeTsv"]  #495 (line in Coconut source)
