#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf2d16ec

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Data/Ini/Config/Bidir.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Ini.Config.Bidir: INI files that are read and written from the same
description, which says where each field goes in a value of your own.

    config = ini(Config("localhost", 8080, nothing), [
        section("NETWORK", [
            _host <.=> field("host", string),
            _port <.=> optional(field("port", number(int))),
        ]),
        section("LOCAL", [_user <.=?> field("user", text)]),
    ])
    parseIni(contents, config).__fmap__(getIniValue)

Updating one that was read changes only the lines that have to change, and
keeps its comments.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #21 (line in Coconut source)
from prelude.Control.Lens.Lens import field as lens_field  #22 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #23 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #24 (line in Coconut source)
from prelude.Data.Ini.Config import flag as _parse_flag  #25 (line in Coconut source)
from prelude.Data.Ini.Config import listWithSeparator as _parse_list  #25 (line in Coconut source)
from prelude.Data.Ini.Config import readable as _parse_readable  #25 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import BlankLine  #26 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import CommentLine  #26 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import IniSection  #26 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import IniValue  #26 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import NormalizedText  #26 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import RawIni  #26 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import normalize  #26 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import parseRawIni  #26 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import printRawIni  #26 (line in Coconut source)
from prelude.Text.Show import show  #29 (line in Coconut source)



# What a file has in it:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_FieldValue(_coconut.typing.Tuple['_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]', '_coconut.typing.Callable[[_coconut_typevar_A_0], str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __match_args__ = ('fvParse', 'fvEmit')  #38 (line in Coconut source)
        def __new__(cls, fvParse: '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]', fvEmit: '_coconut.typing.Callable[[_coconut_typevar_A_0], str]'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def fvParse(self) -> '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def fvEmit(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], str]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_FieldValue(_coconut.typing.NamedTuple("FieldValue", [("fvParse", '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]'), ("fvEmit", '_coconut.typing.Callable[[_coconut_typevar_A_0], str]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class FieldValue(_coconut_data_fields_FieldValue[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
    """data FieldValue a = FieldValue {fvParse :: Text -> Either String a, fvEmit :: a -> Text}"""  #39 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('fvParse', 'fvEmit')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        fvParse: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]  #38 (line in Coconut source)
        fvEmit: _coconut.typing.Callable[[_coconut_typevar_A_0], str]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fvParse, fvEmit,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fvParse', 'fvEmit'))  #38 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_FieldDescription(_coconut.typing.Tuple['NormalizedText', 'FieldValue[_coconut_typevar_A_1]', '_coconut.typing.Sequence[str]', 'Maybe[str]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
        __match_args__ = ('fdName', 'fdValue', 'fdComment', 'fdDummy', 'fdSkipIfMissing')  #42 (line in Coconut source)
        def __new__(cls,  #42 (line in Coconut source)
            fdName: 'NormalizedText',  #43 (line in Coconut source)
            fdValue: 'FieldValue[_coconut_typevar_A_1]',  #44 (line in Coconut source)
            fdComment: '_coconut.typing.Sequence[str]',  #45 (line in Coconut source)
            fdDummy: 'Maybe[str]',  #46 (line in Coconut source)
            fdSkipIfMissing: 'bool'):  #47 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def fdName(self) -> 'NormalizedText':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def fdValue(self) -> 'FieldValue[_coconut_typevar_A_1]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def fdComment(self) -> '_coconut.typing.Sequence[str]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def fdDummy(self) -> 'Maybe[str]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def fdSkipIfMissing(self) -> 'bool':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_FieldDescription(_coconut.typing.NamedTuple("FieldDescription", [("fdName", 'NormalizedText'), ("fdValue", 'FieldValue[_coconut_typevar_A_1]'), ("fdComment", '_coconut.typing.Sequence[str]'), ("fdDummy", 'Maybe[str]'), ("fdSkipIfMissing", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class FieldDescription(_coconut_data_fields_FieldDescription[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
    """data FieldDescription t -- see field"""  #49 (line in Coconut source)


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('fdName', 'fdValue', 'fdComment', 'fdDummy', 'fdSkipIfMissing')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        fdName: NormalizedText  #42 (line in Coconut source)
        fdValue: FieldValue[_coconut_typevar_A_1]  #42 (line in Coconut source)
        fdComment: _coconut.typing.Sequence[str]  #42 (line in Coconut source)
        fdDummy: Maybe[str]  #42 (line in Coconut source)
        fdSkipIfMissing: bool  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fdName, fdValue, fdComment, fdDummy, fdSkipIfMissing,) = _coconut.data_field_getters(5)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    def __new__(cls,  #42 (line in Coconut source)
        fdName: NormalizedText,  #43 (line in Coconut source)
        fdValue: FieldValue[_coconut_typevar_A_1],  #44 (line in Coconut source)
        fdComment: _coconut.typing.Sequence[str]=(),  #45 (line in Coconut source)
        fdDummy: Maybe[str]=nothing,  #46 (line in Coconut source)
        fdSkipIfMissing: bool=False):  #47 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fdName, fdValue, fdComment, fdDummy, fdSkipIfMissing))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #42 (line in Coconut source)
        _field_defaults = {"fdComment": __new__.__defaults__[0], "fdDummy": __new__.__defaults__[1], "fdSkipIfMissing": __new__.__defaults__[2]}  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fdName', 'fdValue', 'fdComment', 'fdDummy', 'fdSkipIfMissing'))  #42 (line in Coconut source)

class Field(_coconut.typing.NamedTuple("Field", [("fieldLens", 'Lens'), ("description", 'FieldDescription[T.Any]'), ("isMaybe", 'bool')])):  #52 (line in Coconut source)
    """data Field s -- what's in a section: see <.=> and <.=?>"""  #53 (line in Coconut source)


    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('fieldLens', 'description', 'isMaybe')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        fieldLens: Lens  #52 (line in Coconut source)
        description: FieldDescription[T.Any]  #52 (line in Coconut source)
        isMaybe: bool  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLens, description, isMaybe,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLens', 'description', 'isMaybe'))  #52 (line in Coconut source)

class Section(_coconut.typing.NamedTuple("Section", [("name", 'NormalizedText'), ("fields", 'T.List[Field]'), ("isOptional", 'bool')])):  #56 (line in Coconut source)
    """data Section s -- see section"""  #57 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('name', 'fields', 'isOptional')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        name: NormalizedText  #56 (line in Coconut source)
        fields: T.List[Field]  #56 (line in Coconut source)
        isOptional: bool  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, fields, isOptional,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'fields', 'isOptional'))  #56 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #60 (line in Coconut source)

def field(name: str, value: FieldValue[_coconut_typevar_A_2]) -> FieldDescription[_coconut_typevar_A_2]:  #60 (line in Coconut source)
    """field :: Text -> FieldValue a -> FieldDescription a"""  #61 (line in Coconut source)
    return FieldDescription(normalize(name + " "), value)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #60 (line in Coconut source)


def _coconut_op_U3c_U2e_U3d_U3e(part: Lens, description: FieldDescription[T.Any]) -> Field:  #65 (line in Coconut source)
    """
    (.=) :: Eq t => Lens' s t -> FieldDescription t -> SectionSpec s ()
    -- the field is this part of the value; use |> before optional or comment, or
    --  call them, since every operator like this has the same precedence
    """  #70 (line in Coconut source)
    return Field(part, description, False)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3d_U3e)  #65 (line in Coconut source)


def _coconut_op_U3c_U2e_U3d_U3f_U3e(part: Lens, description: FieldDescription[T.Any]) -> Field:  #74 (line in Coconut source)
    """
    (.=?) :: Eq t => Lens' s (Maybe t) -> FieldDescription t -> SectionSpec s ()
    -- the same, for a Maybe, which is Nothing if there's no such field
    """  #78 (line in Coconut source)
    return Field(part, description, True)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3d_U3f_U3e)  #74 (line in Coconut source)


def section(name: str, fields: _coconut.typing.Iterable[Field]) -> Section:  #82 (line in Coconut source)
    """section :: Text -> SectionSpec s () -> IniSpec s () -- which can be left out if all of its fields can"""  #83 (line in Coconut source)
    _coconut_where_entries_0 = list(fields)  #85 (line in Coconut source)


    return Section(normalize(name), _coconut_where_entries_0, all((f.isMaybe or f.description.fdSkipIfMissing for f in _coconut_where_entries_0)))  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(section)  #82 (line in Coconut source)


def allOptional(part: Section) -> Section:  #88 (line in Coconut source)
    """allOptional :: (SectionSpec s () -> IniSpec s ()) -> SectionSpec s () -> IniSpec s ()"""  #89 (line in Coconut source)
    return Section(part.name, [f._replace(description=optional(f.description)) for f in part.fields], True)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allOptional)  #88 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def comment(lines: _coconut.typing.Iterable[str], description: FieldDescription[_coconut_typevar_A_3]) -> FieldDescription[_coconut_typevar_A_3]:  #93 (line in Coconut source)
    """comment :: [Text] -> FieldDescription t -> FieldDescription t -- to be written before it"""  #94 (line in Coconut source)
    return _coconut_tail_call_of(description._replace)(fdComment=tuple(lines))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(comment)  #93 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def placeholderValue(value: str, description: FieldDescription[_coconut_typevar_A_4]) -> FieldDescription[_coconut_typevar_A_4]:  #98 (line in Coconut source)
    """placeholderValue :: Text -> FieldDescription t -> FieldDescription t -- to be written if it hasn't been read"""  #99 (line in Coconut source)
    return _coconut_tail_call_of(description._replace)(fdDummy=Just(value))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(placeholderValue)  #98 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def optional(description: FieldDescription[_coconut_typevar_A_5]) -> FieldDescription[_coconut_typevar_A_5]:  #103 (line in Coconut source)
    """optional :: FieldDescription t -> FieldDescription t -- keeps what the value had if there's no such field"""  #104 (line in Coconut source)
    return _coconut_tail_call_of(description._replace)(fdSkipIfMissing=True)  #105 (line in Coconut source)


#: text, string :: FieldValue Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #103 (line in Coconut source)


text: FieldValue[str] = FieldValue(Right, ident)  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
string: FieldValue[str] = text  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)

#: bool :: FieldValue Bool
bool_: FieldValue[bool] = FieldValue(_parse_flag, lambda x: "true" if x else "false")  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def flag(name: str) -> FieldDescription[bool]:  #116 (line in Coconut source)
    """flag :: Text -> FieldDescription Bool"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(field)(name, bool_)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag)  #116 (line in Coconut source)


def readable(typ: T.Any) -> FieldValue[T.Any]:  #121 (line in Coconut source)
    """readable :: (Show a, Read a, Typeable a) => FieldValue a -- of this type"""  #122 (line in Coconut source)
    return FieldValue(_parse_readable(typ), show)  #123 (line in Coconut source)


#: number :: (Show a, Read a, Num a, Typeable a) => FieldValue a -- number(int)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readable)  #121 (line in Coconut source)


number = readable  #127 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #130 (line in Coconut source)

def listWithSeparator(separator: str, item: FieldValue[_coconut_typevar_A_6]) -> FieldValue[T.List[_coconut_typevar_A_6]]:  #130 (line in Coconut source)
    """listWithSeparator :: IsList l => Text -> FieldValue (Item l) -> FieldValue l"""  #131 (line in Coconut source)
    return FieldValue(_coconut_partial(_parse_list, separator, item.fvParse), lambda xs: separator.join(map(item.fvEmit, xs)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listWithSeparator)  #130 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #135 (line in Coconut source)

def pairWithSeparator(left: FieldValue[_coconut_typevar_A_7], separator: str, right: FieldValue[_coconut_typevar_B_0]) -> FieldValue[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_0])]:  #135 (line in Coconut source)
    """pairWithSeparator :: FieldValue l -> Text -> FieldValue r -> FieldValue (l, r)"""  #136 (line in Coconut source)
    return FieldValue(  #137 (line in Coconut source)
        lambda whole: left.fvParse(whole.partition(separator)[0].strip()).__bind__(  #138 (line in Coconut source)
            lambda x: right.fvParse(whole.partition(separator)[2].strip()).__fmap__(lambda y: (x, y))),  #139 (line in Coconut source)
        lambda pair: left.fvEmit(pair[0]) + separator + right.fvEmit(pair[1]))  #141 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairWithSeparator)  #135 (line in Coconut source)


class _coconut_union_UpdateCommentPolicy(_coconut.union_base):  #148 (line in Coconut source)
    """
    data UpdateCommentPolicy = CommentPolicyNone | CommentPolicyAddFieldComment
        | CommentPolicyAddDefaultComment (Seq Text)
    -- which comment new fields get
    """  #153 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    if TYPE_CHECKING:  #148 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CommentPolicyNone], _coconut.typing.Type[CommentPolicyAddFieldComment], _coconut.typing.Type[CommentPolicyAddDefaultComment]], ...]]'  #148 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UpdateCommentPolicy]]'  #148 (line in Coconut source)
    else:  #148 (line in Coconut source)
        _coconut_union_variants = ('CommentPolicyNone', 'CommentPolicyAddFieldComment', 'CommentPolicyAddDefaultComment')  #148 (line in Coconut source)
_coconut.class_named(_coconut_py_str('UpdateCommentPolicy'))(_coconut_union_UpdateCommentPolicy)  #148 (line in Coconut source)
class CommentPolicyNone(_coconut_union_UpdateCommentPolicy, _coconut.collections.namedtuple("CommentPolicyNone", ()), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ()  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

class CommentPolicyAddFieldComment(_coconut_union_UpdateCommentPolicy, _coconut.collections.namedtuple("CommentPolicyAddFieldComment", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)

class CommentPolicyAddDefaultComment(_coconut_union_UpdateCommentPolicy, _coconut.typing.NamedTuple("CommentPolicyAddDefaultComment", [("lines", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('lines',)  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        lines: _coconut.typing.Sequence[str]  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines,) = _coconut.data_field_getters(1)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines',))  #156 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    UpdateCommentPolicy = CommentPolicyNone | CommentPolicyAddFieldComment | CommentPolicyAddDefaultComment  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    _coconut_union_UpdateCommentPolicy.__union_variants__ = (CommentPolicyNone, CommentPolicyAddFieldComment, CommentPolicyAddDefaultComment)  #148 (line in Coconut source)
    _coconut_union_UpdateCommentPolicy.__union__ = _coconut_union_UpdateCommentPolicy  #148 (line in Coconut source)
    UpdateCommentPolicy = _coconut_union_UpdateCommentPolicy  #148 (line in Coconut source)

class UpdatePolicy(_coconut.typing.NamedTuple("UpdatePolicy", [("updateAddOptionalFields", 'bool'), ("updateIgnoreExtraneousFields", 'bool'), ("updateGeneratedCommentPolicy", 'UpdateCommentPolicy')])):  #159 (line in Coconut source)
    """
    data UpdatePolicy = UpdatePolicy {updateAddOptionalFields, updateIgnoreExtraneousFields :: Bool,
        updateGeneratedCommentPolicy :: UpdateCommentPolicy}
    -- are optional fields that the file doesn't have added, and are fields that aren't known kept?
    """  #168 (line in Coconut source)


#: defaultUpdatePolicy :: UpdatePolicy
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('updateAddOptionalFields', 'updateIgnoreExtraneousFields', 'updateGeneratedCommentPolicy')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        updateAddOptionalFields: bool  #159 (line in Coconut source)
        updateIgnoreExtraneousFields: bool  #159 (line in Coconut source)
        updateGeneratedCommentPolicy: UpdateCommentPolicy  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (updateAddOptionalFields, updateIgnoreExtraneousFields, updateGeneratedCommentPolicy,) = _coconut.data_field_getters(3)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    def __new__(cls,  #159 (line in Coconut source)
        updateAddOptionalFields: bool=False,  #160 (line in Coconut source)
        updateIgnoreExtraneousFields: bool=True,  #161 (line in Coconut source)
        updateGeneratedCommentPolicy: UpdateCommentPolicy=CommentPolicyNone()):  #162 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (updateAddOptionalFields, updateIgnoreExtraneousFields, updateGeneratedCommentPolicy))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #159 (line in Coconut source)
        _field_defaults = {"updateAddOptionalFields": __new__.__defaults__[0], "updateIgnoreExtraneousFields": __new__.__defaults__[1], "updateGeneratedCommentPolicy": __new__.__defaults__[2]}  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('updateAddOptionalFields', 'updateIgnoreExtraneousFields', 'updateGeneratedCommentPolicy'))  #159 (line in Coconut source)

defaultUpdatePolicy = UpdatePolicy()  #172 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #175 (line in Coconut source)
if TYPE_CHECKING:  #175 (line in Coconut source)
    class _coconut_data_fields_Ini(_coconut.typing.Tuple['T.List[Section]', '_coconut_typevar_S_0', '_coconut_typevar_S_0', 'Maybe[RawIni]', 'UpdatePolicy'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #175 (line in Coconut source)
        __match_args__ = ('spec', 'current', 'default', 'last', 'policy')  #175 (line in Coconut source)
        def __new__(cls,  #175 (line in Coconut source)
            spec: 'T.List[Section]', current: '_coconut_typevar_S_0', default: '_coconut_typevar_S_0', last: 'Maybe[RawIni]', policy: 'UpdatePolicy'):  #176 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def spec(self) -> 'T.List[Section]':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def current(self) -> '_coconut_typevar_S_0':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def default(self) -> '_coconut_typevar_S_0':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def last(self) -> 'Maybe[RawIni]':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def policy(self) -> 'UpdatePolicy':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    class _coconut_data_fields_Ini(_coconut.typing.NamedTuple("Ini", [("spec", 'T.List[Section]'), ("current", '_coconut_typevar_S_0'), ("default", '_coconut_typevar_S_0'), ("last", 'Maybe[RawIni]'), ("policy", 'UpdatePolicy')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #175 (line in Coconut source)
        __slots__ = ()  #175 (line in Coconut source)
class Ini(_coconut_data_fields_Ini[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #175 (line in Coconut source)
    """data Ini s -- a value, its description, and the file that it was read from"""  #178 (line in Coconut source)


    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('spec', 'current', 'default', 'last', 'policy')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        spec: T.List[Section]  #175 (line in Coconut source)
        current: _coconut_typevar_S_0  #175 (line in Coconut source)
        default: _coconut_typevar_S_0  #175 (line in Coconut source)
        last: Maybe[RawIni]  #175 (line in Coconut source)
        policy: UpdatePolicy  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec, current, default, last, policy,) = _coconut.data_field_getters(5)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec', 'current', 'default', 'last', 'policy'))  #175 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #181 (line in Coconut source)

def ini(default: _coconut_typevar_S_1, spec: _coconut.typing.Iterable[Section]) -> Ini[_coconut_typevar_S_1]:  #181 (line in Coconut source)
    """ini :: s -> IniSpec s () -> Ini s"""  #182 (line in Coconut source)
    return Ini(list(spec), default, default, nothing, defaultUpdatePolicy)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ini)  #181 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #186 (line in Coconut source)

def getIniValue(file: Ini[_coconut_typevar_S_2]) -> _coconut_typevar_S_2:  #186 (line in Coconut source)
    """getIniValue :: Ini s -> s"""  #187 (line in Coconut source)
    return file.current  #188 (line in Coconut source)


#: iniValueL :: Lens' (Ini s) s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getIniValue)  #186 (line in Coconut source)


iniValueL = lens_field("current")  #192 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def setIniUpdatePolicy(policy: UpdatePolicy, file: Ini[_coconut_typevar_S_3]) -> Ini[_coconut_typevar_S_3]:  #195 (line in Coconut source)
    """setIniUpdatePolicy :: UpdatePolicy -> Ini s -> Ini s"""  #196 (line in Coconut source)
    return _coconut_tail_call_of(file._replace)(policy=policy)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIniUpdatePolicy)  #195 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def getRawIni(file: Ini[T.Any]) -> RawIni:  #200 (line in Coconut source)
    """getRawIni :: Ini s -> RawIni"""  #201 (line in Coconut source)
    _coconut_case_match_to_0 = file.last  #202 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #203 (line in Coconut source)
        _coconut_match_set_name_raw = _coconut_sentinel  #203 (line in Coconut source)
        raw = _coconut_sentinel  #203 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #203 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #203 (line in Coconut source)
            _coconut_match_set_name_raw = _coconut_match_temp_0[0]  #203 (line in Coconut source)
            _coconut_case_match_check_0 = True  #203 (line in Coconut source)
    if _coconut_case_match_check_0:  #203 (line in Coconut source)
        raw = _coconut_match_set_name_raw  #203 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #203 (line in Coconut source)
        return raw  #203 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #204 (line in Coconut source)
        if TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #204 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #204 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #204 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #204 (line in Coconut source)
                _coconut_case_match_check_0 = True  #204 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #204 (line in Coconut source)
            return _coconut_tail_call_of(RawIni)([  #204 (line in Coconut source)
                (part.name, IniSection(part.name.actualText, [_written(f, file.current) for f in part.fields]))  #205 (line in Coconut source)
                for part in file.spec])  #206 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #202 (line in Coconut source)
                _coconut.match_already_handled()  #202 (line in Coconut source)
            else:  #202 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #202 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #202 (line in Coconut source)

    raise _coconut_MatchError('match file.last:', _coconut_case_match_to_0)  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRawIni)  #200 (line in Coconut source)


def _written(f: Field, value: T.Any) -> (_coconut.typing.Tuple[NormalizedText, IniValue]):  #210 (line in Coconut source)
    description = f.description  #211 (line in Coconut source)
    emitted = _emitted(f, value)  #212 (line in Coconut source)
    _coconut_case_match_to_1 = (description.fdDummy, emitted)  #213 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #214 (line in Coconut source)
    if TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #214 (line in Coconut source)
        _coconut_match_set_name_dummy = _coconut_sentinel  #214 (line in Coconut source)
        dummy = _coconut_sentinel  #214 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #214 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_1[0]  #214 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_2, Just):  #214 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #214 (line in Coconut source)
                _coconut_match_set_name_dummy = _coconut_match_temp_3[0]  #214 (line in Coconut source)
                _coconut_case_match_check_1 = True  #214 (line in Coconut source)
    if _coconut_case_match_check_1:  #214 (line in Coconut source)
        dummy = _coconut_match_set_name_dummy  #214 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #214 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(dummy), _) = " " + dummy\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #214 (line in Coconut source)
        shown = " " + dummy  #214 (line in Coconut source)
    else:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #215 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #215 (line in Coconut source)
            x = _coconut_sentinel  #215 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #215 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_1[1]  #215 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_4, Just):  #215 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #215 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #215 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_1:  #215 (line in Coconut source)
            x = _coconut_match_set_name_x  #215 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #215 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(x)) = " " + x\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #215 (line in Coconut source)
            shown = " " + x  #215 (line in Coconut source)
        else:  #216 (line in Coconut source)
            shown = " "  #216 (line in Coconut source)
    return description.fdName, IniValue(  #217 (line in Coconut source)
        0, description.fdName.actualText, shown, _comments(description.fdComment), f.isMaybe)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #210 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _emitted(f: Field, value: T.Any) -> Maybe[str]:  #222 (line in Coconut source)
    found = view(f.fieldLens, value)  #223 (line in Coconut source)
    if f.isMaybe:  #224 (line in Coconut source)
        return _coconut_tail_call_of(found.__fmap__)(f.description.fdValue.fvEmit)  #224 (line in Coconut source)
    return _coconut_tail_call_of(Just)(f.description.fdValue.fvEmit(found))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emitted)  #222 (line in Coconut source)


def _comments(lines: _coconut.typing.Sequence[str]) -> T.List[BlankLine]:  #227 (line in Coconut source)
    return [CommentLine("#", " " + line) for line in lines]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comments)  #227 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def serializeIni(file: Ini[T.Any]) -> str:  #230 (line in Coconut source)
    """serializeIni :: Ini s -> Text -- if it was read, just as it was, apart from what was updated"""  #231 (line in Coconut source)
    return _coconut_tail_call_of(printRawIni)(getRawIni(file))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeIni)  #230 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def parseIni(contents: str, file: Ini[_coconut_typevar_S_4]) -> Either[str, Ini[_coconut_typevar_S_4]]:  #235 (line in Coconut source)
    """parseIni :: Text -> Ini s -> Either String (Ini s)"""  #236 (line in Coconut source)
    return _coconut_tail_call_of(parseRawIni(contents).__bind__)(lambda raw: reduce(  #237 (line in Coconut source)
        lambda so_far, part: so_far.__bind__(_coconut_partial(_parse_section, part, raw)), file.spec, Right(file.current)  #238 (line in Coconut source)
        ).__fmap__(lambda value: file._replace(current=value, last=Just(raw))))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIni)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _parse_section(part: Section, raw: RawIni, value: T.Any) -> Either[str, T.Any]:  #242 (line in Coconut source)
    _coconut_case_match_to_2 = dict(reversed(raw.fromRawIni)).get(part.name, None)  #243 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #244 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #244 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #244 (line in Coconut source)
        _coconut_case_match_check_2 = True  #244 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #244 (line in Coconut source)
        if part.isOptional:  #244 (line in Coconut source)
            return _coconut_tail_call_of(Right)(value)  #244 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #244 (line in Coconut source)
            f"Unable to find section {show(part.name.normalizedText)}")  #245 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        found = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #247 (line in Coconut source)
        try: assert _coconut_case_match_to_2 is not None  #247 (line in Coconut source)
        finally: pass  #247 (line in Coconut source)
    found = _coconut_case_match_to_2  #247 (line in Coconut source)
    return reduce(  #247 (line in Coconut source)
        lambda so_far, f: so_far.__bind__(_coconut_partial(_parse_field, f, dict(reversed(found.isVals)))), part.fields, Right(value))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_section)  #242 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _parse_field(f: Field, values: T.Dict[NormalizedText, IniValue], value: T.Any) -> Either[str, T.Any]:  #252 (line in Coconut source)
    name, reader = f.description.fdName, f.description.fdValue  #253 (line in Coconut source)
    if name in values:  #254 (line in Coconut source)
        return _coconut_tail_call_of(reader.fvParse(values[name].vValue.strip()).__fmap__)(  #255 (line in Coconut source)
            lambda x: set(f.fieldLens, Just(x) if f.isMaybe else x, value))  #256 (line in Coconut source)
    if f.isMaybe:  #258 (line in Coconut source)
        return _coconut_tail_call_of(Right)(set(f.fieldLens, nothing, value))  #258 (line in Coconut source)
    if (f.description.fdSkipIfMissing):  #259 (line in Coconut source)
        return _coconut_tail_call_of(Right)(value)  #258 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"Unable to find field {show(name.normalizedText)}")  #260 (line in Coconut source)


# Updating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #252 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def updateIni(value: _coconut_typevar_S_5, file: Ini[_coconut_typevar_S_5]) -> Ini[_coconut_typevar_S_5]:  #266 (line in Coconut source)
    """
    updateIni :: s -> Ini s -> Ini s
    -- a field that's still the same is left as it was written, and one that
    --  the file doesn't have is added if it isn't the default (what config-ini
    --  loses, the comments before a field that has changed, is kept)
    """  #272 (line in Coconut source)
    parts = {part.name: part for part in file.spec}  #273 (line in Coconut source)
    raw = getRawIni(file).fromRawIni  #274 (line in Coconut source)
    names = {name for name, _ in raw}  #275 (line in Coconut source)
    unknown = [name.actualText for name in names if name not in parts]  #276 (line in Coconut source)
    if unknown:  #277 (line in Coconut source)
        raise ValueError(f"Unexpected top-level section: {unknown[0]!r}")  #278 (line in Coconut source)
    added = [  #279 (line in Coconut source)
        (part.name, IniSection(part.name.actualText, new))  #280 (line in Coconut source)
        for part in file.spec  #281 (line in Coconut source)
        if part.name not in names  #282 (line in Coconut source)
        for new in [_new_fields(part, value, file),]  #283 (line in Coconut source)
        if new]  #284 (line in Coconut source)
    return _coconut_tail_call_of(file._replace)(current=value, last=Just(RawIni([  #286 (line in Coconut source)
        (name, found._replace(isVals=_updated(parts[name], found, value, file.policy))) for name, found in raw  #287 (line in Coconut source)
        ] + added)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateIni)  #266 (line in Coconut source)


def _new_fields(part: Section, value: T.Any, file: Ini[T.Any]) -> T.List[(_coconut.typing.Tuple[NormalizedText, IniValue])]:  #291 (line in Coconut source)
    return [_new_value(f, x, file.policy)  #292 (line in Coconut source)
        for f in part.fields  #293 (line in Coconut source)
        for x in (maybe)([], lambda x: [x,], _emitted(f, value))  #294 (line in Coconut source)
        if f.isMaybe or file.policy.updateAddOptionalFields or (  #295 (line in Coconut source)
            view(f.fieldLens, value) != view(f.fieldLens, file.default))]  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_fields)  #291 (line in Coconut source)


def _new_value(f: Field, emitted: str, policy: UpdatePolicy) -> (_coconut.typing.Tuple[NormalizedText, IniValue]):  #301 (line in Coconut source)
    _coconut_case_match_to_3 = policy.updateGeneratedCommentPolicy  #302 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #303 (line in Coconut source)
    if TYPE_CHECKING:  #303 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #303 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyNone):  #303 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is CommentPolicyNone and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, CommentPolicyNone, 'CommentPolicyNone', 0)  #303 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #303 (line in Coconut source)
            _coconut_case_match_check_3 = True  #303 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            try: assert _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyNone)  #303 (line in Coconut source)
            finally: pass  #303 (line in Coconut source)
        lines = ()  #303 (line in Coconut source)
    else:  #304 (line in Coconut source)
        if TYPE_CHECKING:  #304 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #304 (line in Coconut source)
            try: assert not _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyNone)  #304 (line in Coconut source)
            finally: pass  #304 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyAddFieldComment):  #304 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is CommentPolicyAddFieldComment and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, CommentPolicyAddFieldComment, 'CommentPolicyAddFieldComment', 0)  #304 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #304 (line in Coconut source)
                _coconut_case_match_check_3 = True  #304 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                try: assert _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyAddFieldComment)  #304 (line in Coconut source)
                finally: pass  #304 (line in Coconut source)
            lines = f.description.fdComment  #304 (line in Coconut source)
        else:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #305 (line in Coconut source)
                try: assert not _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyAddFieldComment)  #305 (line in Coconut source)
                finally: pass  #305 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #305 (line in Coconut source)
                default = _coconut_sentinel  #305 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyAddDefaultComment):  #305 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is CommentPolicyAddDefaultComment and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, CommentPolicyAddDefaultComment, 'CommentPolicyAddDefaultComment', 1)  #305 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #305 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_8[0]  #305 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #305 (line in Coconut source)
            if _coconut_case_match_check_3:  #305 (line in Coconut source)
                default = _coconut_match_set_name_default  #305 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #305 (line in Coconut source)
                if TYPE_CHECKING:  #305 (line in Coconut source)
                    try: assert _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyAddDefaultComment)  #305 (line in Coconut source)
                    finally: pass  #305 (line in Coconut source)
                lines = default  #305 (line in Coconut source)
            else:  #302 (line in Coconut source)
                if TYPE_CHECKING:  #302 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyNone) or _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyAddFieldComment) or _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyAddDefaultComment):  #302 (line in Coconut source)
                        _coconut.match_already_handled()  #302 (line in Coconut source)
                    else:  #302 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #302 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #302 (line in Coconut source)

                if _coconut_case_match_check_3 is False:  #302 (line in Coconut source)
                    raise _coconut_MatchError('lines = match policy.updateGeneratedCommentPolicy:', _coconut_case_match_to_3)  #302 (line in Coconut source)

    name = f.description.fdName  #306 (line in Coconut source)
    return name, IniValue(0, name.actualText, " " + emitted, _comments(lines), False, "=")  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_value)  #301 (line in Coconut source)


def _updated(  #310 (line in Coconut source)
    part: Section, found: IniSection, value: T.Any, policy: UpdatePolicy  #311 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[NormalizedText, IniValue])]:  #312 (line in Coconut source)
    fields = {f.description.fdName: f for f in part.fields}  #313 (line in Coconut source)

    @_coconut_tco  #315 (line in Coconut source)
    def kept(name: NormalizedText, old: IniValue) -> T.List[(_coconut.typing.Tuple[NormalizedText, IniValue])]:  #315 (line in Coconut source)
        if name not in fields:  #316 (line in Coconut source)
            if policy.updateIgnoreExtraneousFields:  #317 (line in Coconut source)
                return [(name, old),]  #318 (line in Coconut source)
            raise ValueError(f"Unexpected field: {name.actualText!r}")  #319 (line in Coconut source)
        f = fields[name]  #320 (line in Coconut source)
        now = view(f.fieldLens, value)  #321 (line in Coconut source)
        parsed = f.description.fdValue.fvParse(old.vValue.strip())  #322 (line in Coconut source)
        if (parsed.__fmap__(Just) if f.isMaybe else parsed) == Right(now):  #323 (line in Coconut source)
            return [(name, old),]  #324 (line in Coconut source)
        return _coconut_tail_call_of((maybe))([], lambda x: [(name, old._replace(vValue=" " + x)),], _emitted(f, value))  #325 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(kept, None, lambda: {"NormalizedText": lambda: NormalizedText, "IniValue": lambda: IniValue, "T": lambda: T, "_coconut": lambda: _coconut})  #315 (line in Coconut source)


    present = {name for name, _ in found.isVals}  #327 (line in Coconut source)
    return [entry for name, old in found.isVals for entry in kept(name, old)] + [  #328 (line in Coconut source)
        _new_value(f, x, policy)  #329 (line in Coconut source)
        for name, f in fields.items()  #330 (line in Coconut source)
        if name not in present and (  #331 (line in Coconut source)
            policy.updateAddOptionalFields or (f.isMaybe and not f.description.fdSkipIfMissing))  #332 (line in Coconut source)
        for x in (maybe)([], lambda x: [x,], _emitted(f, value))]  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #310 (line in Coconut source)


__all__ = [  #338 (line in Coconut source)
    "FieldValue",  #339 (line in Coconut source)
    "FieldDescription",  #340 (line in Coconut source)
    "Field",  #341 (line in Coconut source)
    "Section",  #342 (line in Coconut source)
    "field",  #343 (line in Coconut source)
    "section",  #344 (line in Coconut source)
    "allOptional",  #345 (line in Coconut source)
    "comment",  #346 (line in Coconut source)
    "placeholderValue",  #347 (line in Coconut source)
    "optional",  #348 (line in Coconut source)
    "text",  #349 (line in Coconut source)
    "string",  #350 (line in Coconut source)
    "bool_",  #351 (line in Coconut source)
    "flag",  #352 (line in Coconut source)
    "readable",  #353 (line in Coconut source)
    "number",  #354 (line in Coconut source)
    "listWithSeparator",  #355 (line in Coconut source)
    "pairWithSeparator",  #356 (line in Coconut source)
    "UpdateCommentPolicy",  #357 (line in Coconut source)
    "UpdatePolicy",  #358 (line in Coconut source)
    "defaultUpdatePolicy",  #359 (line in Coconut source)
    "Ini",  #360 (line in Coconut source)
    "ini",  #361 (line in Coconut source)
    "getIniValue",  #362 (line in Coconut source)
    "iniValueL",  #363 (line in Coconut source)
    "setIniUpdatePolicy",  #364 (line in Coconut source)
    "getRawIni",  #365 (line in Coconut source)
    "serializeIni",  #366 (line in Coconut source)
    "parseIni",  #367 (line in Coconut source)
    "updateIni", "_coconut_op_U3c_U2e_U3d_U3e", "_coconut_op_U3c_U2e_U3d_U3f_U3e",  #368 (line in Coconut source)
    "CommentPolicyNone",  #371 (line in Coconut source)
    "CommentPolicyAddFieldComment",  #372 (line in Coconut source)
    "CommentPolicyAddDefaultComment"]  #373 (line in Coconut source)
