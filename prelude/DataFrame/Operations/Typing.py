#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe06e75b5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Operations/Typing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Operations.Typing: finding out what type a column of text has.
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
from prelude.base.types import Either as _Either  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import Nothing  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Column import ensureNullable  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #9 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #10 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import isNullish  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import parseTimeOpt  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import readBool  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import readDouble  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import readInt  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Types import nullable  #18 (line in Coconut source)


class _coconut_union_SafeReadMode(_coconut.union_base):  #21 (line in Coconut source)
    """
    data SafeReadMode = NoSafeRead | MaybeRead | EitherRead
    -- whether what's missing makes a column one of Maybes; or whether any column is
    --  one of Maybes; or of Eithers, with the text that couldn't be read on the left
    """  #26 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoSafeRead], _coconut.typing.Type[MaybeRead], _coconut.typing.Type[EitherRead]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SafeReadMode]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('NoSafeRead', 'MaybeRead', 'EitherRead')  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SafeReadMode = _coconut.class_named(_coconut_py_str('SafeReadMode'))(_coconut_union_SafeReadMode)  #21 (line in Coconut source)
class NoSafeRead(_coconut_union_SafeReadMode, _coconut.collections.namedtuple("NoSafeRead", ()), _coconut.union_variant):  #27 (line in Coconut source)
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

class MaybeRead(_coconut_union_SafeReadMode, _coconut.collections.namedtuple("MaybeRead", ()), _coconut.union_variant):  #28 (line in Coconut source)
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

class EitherRead(_coconut_union_SafeReadMode, _coconut.collections.namedtuple("EitherRead", ()), _coconut.union_variant):  #29 (line in Coconut source)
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    SafeReadMode: _coconut.typing.TypeAlias = NoSafeRead | MaybeRead | EitherRead  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_SafeReadMode.__union_variants__ = (NoSafeRead, MaybeRead, EitherRead)  #21 (line in Coconut source)
    _coconut_union_SafeReadMode.__union__ = _coconut_union_SafeReadMode  #21 (line in Coconut source)
    SafeReadMode = _coconut_union_SafeReadMode  #21 (line in Coconut source)

class ParseOptions(_coconut.NamedTuple("ParseOptions", [("missingValues", '_coconut.typing.Sequence[str]'), ("sampleSize", 'int'), ("parseSafe", 'SafeReadMode'), ("parseSafeOverrides", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, SafeReadMode])]'), ("parseDateFormat", 'str')])):  #32 (line in Coconut source)
    """
    data ParseOptions
    """  #41 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('missingValues', 'sampleSize', 'parseSafe', 'parseSafeOverrides', 'parseDateFormat')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        missingValues: _coconut.typing.Sequence[str]  #32 (line in Coconut source)
        sampleSize: int  #32 (line in Coconut source)
        parseSafe: SafeReadMode  #32 (line in Coconut source)
        parseSafeOverrides: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, SafeReadMode])]  #32 (line in Coconut source)
        parseDateFormat: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (missingValues, sampleSize, parseSafe, parseSafeOverrides, parseDateFormat,) = _coconut.data_field_getters(5)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    def __new__(cls,  #32 (line in Coconut source)
        missingValues: _coconut.typing.Sequence[str]=(),  #33 (line in Coconut source)
        sampleSize: int=100,  #34 (line in Coconut source)
        parseSafe: SafeReadMode=MaybeRead(),  #35 (line in Coconut source)
        parseSafeOverrides: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, SafeReadMode])]=(),  #36 (line in Coconut source)
        parseDateFormat: str="%Y-%m-%d"):  #37 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (missingValues, sampleSize, parseSafe, parseSafeOverrides, parseDateFormat))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #32 (line in Coconut source)
        _field_defaults = {"missingValues": __new__.__defaults__[0], "sampleSize": __new__.__defaults__[1], "parseSafe": __new__.__defaults__[2], "parseSafeOverrides": __new__.__defaults__[3], "parseDateFormat": __new__.__defaults__[4]}  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('missingValues', 'sampleSize', 'parseSafe', 'parseSafeOverrides', 'parseDateFormat'))  #32 (line in Coconut source)

defaultParseOptions: ParseOptions = ParseOptions()  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def effectiveSafeRead(  #47 (line in Coconut source)
    default: SafeReadMode,  #48 (line in Coconut source)
    overrides: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, SafeReadMode])],  #49 (line in Coconut source)
    name: str  #50 (line in Coconut source)
    ) -> SafeReadMode:  #51 (line in Coconut source)
    """
    effectiveSafeRead
        :: SafeReadMode -> [(Text, SafeReadMode)] -> Text -> SafeReadMode
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(dict(overrides).get)(name, default)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effectiveSafeRead)  #47 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def parseDefaults(options: ParseOptions, df: DataFrame) -> DataFrame:  #59 (line in Coconut source)
    """
    parseDefaults :: ParseOptions -> DataFrame -> DataFrame
    -- with columns of text as what that looks like
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(df._replace)(columns=frozendict([(  #64 (line in Coconut source)
            name,  #66 (line in Coconut source)
            parseDefault(  #67 (line in Coconut source)
                options._replace(  #68 (line in Coconut source)
                    parseSafe=effectiveSafeRead(  #69 (line in Coconut source)
                        options.parseSafe, options.parseSafeOverrides, name)),  #70 (line in Coconut source)
                column))  #73 (line in Coconut source)
        for name, column in df.columns.items()]))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDefaults)  #59 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def parseDefault(options: ParseOptions, column: Column) -> Column:  #80 (line in Coconut source)
    """
    parseDefault :: ParseOptions -> Column -> Column
    """  #83 (line in Coconut source)
    if baseType(column.tp) is str:  #92 (line in Coconut source)
        return _coconut_tail_call_of(parseTexts)(  #85 (line in Coconut source)
                options, [  #86 (line in Coconut source)
                    fromMaybe("", x) if (isinstance)(x, (Just, Nothing)) else x  #88 (line in Coconut source)
                    for x in column.values])  #89 (line in Coconut source)
    return column  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDefault)  #80 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def parseTexts(options: ParseOptions, texts: _coconut.typing.Sequence[str]) -> Column:  #96 (line in Coconut source)
    """
    parseFromExamples :: ParseOptions -> Vector Text -> Column
    -- the type is the first of Bool, Int, Double, and Day that all of a sample can be
    --  read as; if that isn't true of the rest, it's a column of text
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(parseCells)(  #102 (line in Coconut source)
        options,  #103 (line in Coconut source)
        (lambda x: not x) if (_coconut.isinstance)(options.parseSafe, NoSafeRead)  #104 (line in Coconut source)
        else (lambda x: isNullish(x) or x in options.missingValues),  #105 (line in Coconut source)
        texts)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTexts)  #96 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def parseCells(  #110 (line in Coconut source)
    options: ParseOptions,  #111 (line in Coconut source)
    is_missing: _coconut.typing.Callable[[str], bool],  #112 (line in Coconut source)
    texts: _coconut.typing.Sequence[str]  #113 (line in Coconut source)
    ) -> Column:  #114 (line in Coconut source)
    """What parseTexts does, where a function says which texts stand for nothing."""  #115 (line in Coconut source)
    readers: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[str], Maybe[T.Any]]])] = [  #116 (line in Coconut source)
        (bool, readBool),  #117 (line in Coconut source)
        (int, readInt),  #118 (line in Coconut source)
        (float, readDouble),  #119 (line in Coconut source)
        (Day, _coconut_partial(parseTimeOpt, options.parseDateFormat))]  #120 (line in Coconut source)
    sample = [x for x in texts[:options.sampleSize] if not is_missing(x)]  #122 (line in Coconut source)
    fitting = [  #123 (line in Coconut source)
        reader for reader in readers  #124 (line in Coconut source)
        if sample and all(((isinstance)(reader[1](x), Just) for x in sample))]  #125 (line in Coconut source)
    if (_coconut.isinstance)(options.parseSafe, EitherRead):  #127 (line in Coconut source)
        return _coconut_tail_call_of(_eithers)(fitting, texts)  #128 (line in Coconut source)
    candidates = readers if not sample else fitting[:1]  #129 (line in Coconut source)
    # (whole numbers can be followed by others)
    tried = [*candidates, *([readers[2],] if candidates[:1] == [readers[1],] else [])]  #131 (line in Coconut source)
    found = next((  #132 (line in Coconut source)
            column  #134 (line in Coconut source)
            for column in (_read_as(r, is_missing, texts) for r in tried)  #135 (line in Coconut source)
            if column is not None),  #136 (line in Coconut source)
        None  #138 (line in Coconut source)
        ) if any((not is_missing(x) for x in texts)) else None  #139 (line in Coconut source)
    result = found if found is not None else _as_text(is_missing, texts)  #140 (line in Coconut source)
    if (_coconut.isinstance)(options.parseSafe, MaybeRead):  #141 (line in Coconut source)
        return _coconut_tail_call_of(ensureNullable)(result)  #141 (line in Coconut source)
    return result  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCells)  #110 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _read_as(  #144 (line in Coconut source)
    reader: (_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[str], Maybe[T.Any]]]),  #145 (line in Coconut source)
    is_missing: _coconut.typing.Callable[[str], bool],  #146 (line in Coconut source)
    texts: _coconut.typing.Sequence[str]) -> _coconut.typing.Optional[Column]:  #147 (line in Coconut source)
    """The column of this type, if everything can be read."""  #149 (line in Coconut source)
    tp, read = reader  #150 (line in Coconut source)
    cells: T.List[T.Any] = [None if is_missing(x) else read(x) for x in texts]  #151 (line in Coconut source)
    if any(((isinstance)(x, Nothing) for x in cells)):  #152 (line in Coconut source)
        return None  #153 (line in Coconut source)
    if None in cells:  #156 (line in Coconut source)
        return _coconut_tail_call_of(fromList)([nothing if x is None else x for x in cells], nullable(tp))  #155 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([x.x for x in cells if x is not None], tp)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_as)  #144 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _as_text(is_missing: _coconut.typing.Callable[[str], bool], texts: _coconut.typing.Sequence[str]) -> Column:  #160 (line in Coconut source)
    if not texts or any(map(is_missing, texts)):  #162 (line in Coconut source)
        return _coconut_tail_call_of(fromList)([nothing if is_missing(x) else Just(x) for x in texts], Maybe[str])  #161 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(texts, str)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_text)  #160 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _eithers(  #166 (line in Coconut source)
    fitting: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[str], Maybe[T.Any]]])],  #167 (line in Coconut source)
    texts: _coconut.typing.Sequence[str]  #168 (line in Coconut source)
    ) -> Column:  #169 (line in Coconut source)
    tp, read = fitting[0] if fitting else (str, lambda x: Just(x) if x else nothing)  #170 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([  #171 (line in Coconut source)
            Right(found.x) if (isinstance)((found := read(x)), Just) else Left(x)  #173 (line in Coconut source)
            for x in texts],  #174 (line in Coconut source)
        T.cast(T.Any, _Either)[str, tp])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eithers)  #166 (line in Coconut source)


__all__ = [  #180 (line in Coconut source)
    "defaultParseOptions",  #181 (line in Coconut source)
    "effectiveSafeRead",  #182 (line in Coconut source)
    "EitherRead",  #183 (line in Coconut source)
    "MaybeRead",  #184 (line in Coconut source)
    "NoSafeRead",  #185 (line in Coconut source)
    "parseCells",  #186 (line in Coconut source)
    "parseDefault",  #187 (line in Coconut source)
    "parseDefaults",  #188 (line in Coconut source)
    "ParseOptions",  #189 (line in Coconut source)
    "parseTexts",  #190 (line in Coconut source)
    "SafeReadMode"]  #191 (line in Coconut source)
