#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7158381

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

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
from prelude.Data.Ini.Config.Raw import BlankLine  #30 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import CommentLine  #30 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import IniSection  #30 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import IniValue  #30 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import NormalizedText  #30 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import RawIni  #30 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import normalize  #30 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import parseRawIni  #30 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import printRawIni  #30 (line in Coconut source)
from prelude.Text.Show import show  #41 (line in Coconut source)



# What a file has in it:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_FieldValue(_coconut.typing.Tuple['_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]', '_coconut.typing.Callable[[_coconut_typevar_A_0], str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __match_args__ = ('fvParse', 'fvEmit')  #50 (line in Coconut source)
        def __new__(cls, fvParse: '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]', fvEmit: '_coconut.typing.Callable[[_coconut_typevar_A_0], str]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def fvParse(self) -> '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def fvEmit(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], str]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_FieldValue(_coconut.NamedTuple("FieldValue", [("fvParse", '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]'), ("fvEmit", '_coconut.typing.Callable[[_coconut_typevar_A_0], str]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class FieldValue(_coconut_data_fields_FieldValue[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
    """data FieldValue a = FieldValue {fvParse :: Text -> Either String a, fvEmit :: a -> Text}"""  #51 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('fvParse', 'fvEmit')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        fvParse: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]  #50 (line in Coconut source)
        fvEmit: _coconut.typing.Callable[[_coconut_typevar_A_0], str]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fvParse, fvEmit,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fvParse', 'fvEmit'))  #50 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields_FieldDescription(_coconut.typing.Tuple['NormalizedText', 'FieldValue[_coconut_typevar_A_1]', '_coconut.typing.Sequence[str]', 'Maybe[str]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #54 (line in Coconut source)
        __match_args__ = ('fdName', 'fdValue', 'fdComment', 'fdDummy', 'fdSkipIfMissing')  #54 (line in Coconut source)
        def __new__(cls,  #54 (line in Coconut source)
            fdName: 'NormalizedText',  #55 (line in Coconut source)
            fdValue: 'FieldValue[_coconut_typevar_A_1]',  #56 (line in Coconut source)
            fdComment: '_coconut.typing.Sequence[str]',  #57 (line in Coconut source)
            fdDummy: 'Maybe[str]',  #58 (line in Coconut source)
            fdSkipIfMissing: 'bool'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def fdName(self) -> 'NormalizedText':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def fdValue(self) -> 'FieldValue[_coconut_typevar_A_1]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def fdComment(self) -> '_coconut.typing.Sequence[str]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def fdDummy(self) -> 'Maybe[str]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def fdSkipIfMissing(self) -> 'bool':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields_FieldDescription(_coconut.NamedTuple("FieldDescription", [("fdName", 'NormalizedText'), ("fdValue", 'FieldValue[_coconut_typevar_A_1]'), ("fdComment", '_coconut.typing.Sequence[str]'), ("fdDummy", 'Maybe[str]'), ("fdSkipIfMissing", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class FieldDescription(_coconut_data_fields_FieldDescription[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #54 (line in Coconut source)
    """data FieldDescription t -- see field"""  #61 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('fdName', 'fdValue', 'fdComment', 'fdDummy', 'fdSkipIfMissing')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        fdName: NormalizedText  #54 (line in Coconut source)
        fdValue: FieldValue[_coconut_typevar_A_1]  #54 (line in Coconut source)
        fdComment: _coconut.typing.Sequence[str]  #54 (line in Coconut source)
        fdDummy: Maybe[str]  #54 (line in Coconut source)
        fdSkipIfMissing: bool  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fdName, fdValue, fdComment, fdDummy, fdSkipIfMissing,) = _coconut.data_field_getters(5)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    def __new__(cls,  #54 (line in Coconut source)
        fdName: NormalizedText,  #55 (line in Coconut source)
        fdValue: FieldValue[_coconut_typevar_A_1],  #56 (line in Coconut source)
        fdComment: _coconut.typing.Sequence[str]=(),  #57 (line in Coconut source)
        fdDummy: Maybe[str]=nothing,  #58 (line in Coconut source)
        fdSkipIfMissing: bool=False):  #59 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fdName, fdValue, fdComment, fdDummy, fdSkipIfMissing))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #54 (line in Coconut source)
        _field_defaults = {"fdComment": __new__.__defaults__[0], "fdDummy": __new__.__defaults__[1], "fdSkipIfMissing": __new__.__defaults__[2]}  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fdName', 'fdValue', 'fdComment', 'fdDummy', 'fdSkipIfMissing'))  #54 (line in Coconut source)

class Field(_coconut.NamedTuple("Field", [("fieldLens", 'Lens'), ("description", 'FieldDescription[T.Any]'), ("isMaybe", 'bool')])):  #64 (line in Coconut source)
    """data Field s -- what's in a section: see <.=> and <.=?>"""  #65 (line in Coconut source)


    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('fieldLens', 'description', 'isMaybe')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        fieldLens: Lens  #64 (line in Coconut source)
        description: FieldDescription[T.Any]  #64 (line in Coconut source)
        isMaybe: bool  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLens, description, isMaybe,) = _coconut.data_field_getters(3)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLens', 'description', 'isMaybe'))  #64 (line in Coconut source)

class Section(_coconut.NamedTuple("Section", [("name", 'NormalizedText'), ("fields", 'T.List[Field]'), ("isOptional", 'bool')])):  #68 (line in Coconut source)
    """data Section s -- see section"""  #69 (line in Coconut source)


    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('name', 'fields', 'isOptional')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        name: NormalizedText  #68 (line in Coconut source)
        fields: T.List[Field]  #68 (line in Coconut source)
        isOptional: bool  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, fields, isOptional,) = _coconut.data_field_getters(3)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'fields', 'isOptional'))  #68 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)

def field(name: str, value: FieldValue[_coconut_typevar_A_2]) -> FieldDescription[_coconut_typevar_A_2]:  #72 (line in Coconut source)
    """field :: Text -> FieldValue a -> FieldDescription a"""  #73 (line in Coconut source)
    return FieldDescription(normalize(name + " "), value)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #72 (line in Coconut source)


def _coconut_op_U3c_U2e_U3d_U3e(part: Lens, description: FieldDescription[T.Any]) -> Field:  #77 (line in Coconut source)
    """
    (.=) :: Eq t => Lens' s t -> FieldDescription t -> SectionSpec s ()
    -- the field is this part of the value; use |> before optional or comment, or
    --  call them, since every operator like this has the same precedence
    """  #82 (line in Coconut source)
    return Field(part, description, False)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3d_U3e)  #77 (line in Coconut source)


def _coconut_op_U3c_U2e_U3d_U3f_U3e(part: Lens, description: FieldDescription[T.Any]) -> Field:  #86 (line in Coconut source)
    """
    (.=?) :: Eq t => Lens' s (Maybe t) -> FieldDescription t -> SectionSpec s ()
    -- the same, for a Maybe, which is Nothing if there's no such field
    """  #90 (line in Coconut source)
    return Field(part, description, True)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3d_U3f_U3e)  #86 (line in Coconut source)


def section(name: str, fields: _coconut.typing.Iterable[Field]) -> Section:  #94 (line in Coconut source)
    """section :: Text -> SectionSpec s () -> IniSpec s () -- which can be left out if all of its fields can"""  #95 (line in Coconut source)
    _coconut_where_entries_0 = list(fields)  #101 (line in Coconut source)


    return Section(  #96 (line in Coconut source)
        normalize(name),  #97 (line in Coconut source)
        _coconut_where_entries_0,  #98 (line in Coconut source)
        all((f.isMaybe or f.description.fdSkipIfMissing for f in _coconut_where_entries_0)))  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(section)  #94 (line in Coconut source)


def allOptional(part: Section) -> Section:  #104 (line in Coconut source)
    """allOptional :: (SectionSpec s () -> IniSpec s ()) -> SectionSpec s () -> IniSpec s ()"""  #105 (line in Coconut source)
    return Section(  #106 (line in Coconut source)
        part.name,  #107 (line in Coconut source)
        [f._replace(description=optional(f.description)) for f in part.fields],  #108 (line in Coconut source)
        True)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allOptional)  #104 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def comment(lines: _coconut.typing.Iterable[str], description: FieldDescription[_coconut_typevar_A_3]) -> FieldDescription[_coconut_typevar_A_3]:  #113 (line in Coconut source)
    """comment :: [Text] -> FieldDescription t -> FieldDescription t -- to be written before it"""  #114 (line in Coconut source)
    return _coconut_tail_call_of(description._replace)(fdComment=tuple(lines))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(comment)  #113 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def placeholderValue(  #118 (line in Coconut source)
    value: str,  #119 (line in Coconut source)
    description: FieldDescription[_coconut_typevar_A_4]  #120 (line in Coconut source)
    ) -> FieldDescription[_coconut_typevar_A_4]:  #121 (line in Coconut source)
    """placeholderValue :: Text -> FieldDescription t -> FieldDescription t -- to be written if it hasn't been read"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(description._replace)(fdDummy=Just(value))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(placeholderValue)  #118 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def optional(description: FieldDescription[_coconut_typevar_A_5]) -> FieldDescription[_coconut_typevar_A_5]:  #126 (line in Coconut source)
    """optional :: FieldDescription t -> FieldDescription t -- keeps what the value had if there's no such field"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(description._replace)(fdSkipIfMissing=True)  #128 (line in Coconut source)


#: text, string :: FieldValue Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #126 (line in Coconut source)


text: FieldValue[str] = FieldValue(Right, ident)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)
string: FieldValue[str] = text  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)

#: bool :: FieldValue Bool
bool_: FieldValue[bool] = FieldValue(_parse_flag, lambda x: "true" if x else "false")  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def flag(name: str) -> FieldDescription[bool]:  #139 (line in Coconut source)
    """flag :: Text -> FieldDescription Bool"""  #140 (line in Coconut source)
    return _coconut_tail_call_of(field)(name, bool_)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag)  #139 (line in Coconut source)


def readable(typ: T.Any) -> FieldValue[T.Any]:  #144 (line in Coconut source)
    """readable :: (Show a, Read a, Typeable a) => FieldValue a -- of this type"""  #145 (line in Coconut source)
    return FieldValue(_parse_readable(typ), show)  #146 (line in Coconut source)


#: number :: (Show a, Read a, Num a, Typeable a) => FieldValue a -- number(int)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readable)  #144 (line in Coconut source)


number = readable  #150 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #153 (line in Coconut source)

def listWithSeparator(separator: str, item: FieldValue[_coconut_typevar_A_6]) -> FieldValue[T.List[_coconut_typevar_A_6]]:  #153 (line in Coconut source)
    """listWithSeparator :: IsList l => Text -> FieldValue (Item l) -> FieldValue l"""  #154 (line in Coconut source)
    return FieldValue(  #155 (line in Coconut source)
        _coconut_partial(_parse_list, separator, item.fvParse), lambda xs: separator.join(map(item.fvEmit, xs)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listWithSeparator)  #153 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #160 (line in Coconut source)

def pairWithSeparator(  #160 (line in Coconut source)
    left: FieldValue[_coconut_typevar_A_7],  #161 (line in Coconut source)
    separator: str,  #162 (line in Coconut source)
    right: FieldValue[_coconut_typevar_B_0]  #163 (line in Coconut source)
    ) -> FieldValue[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_0])]:  #164 (line in Coconut source)
    """pairWithSeparator :: FieldValue l -> Text -> FieldValue r -> FieldValue (l, r)"""  #165 (line in Coconut source)
    return FieldValue(  #166 (line in Coconut source)
        lambda whole: left.fvParse(whole.partition(separator)[0].strip()).__bind__(  #167 (line in Coconut source)
            lambda x: right.fvParse(whole.partition(separator)[2].strip()).__fmap__(  #168 (line in Coconut source)
                lambda y: (x, y))),  #169 (line in Coconut source)
        lambda pair: left.fvEmit(pair[0]) + separator + right.fvEmit(pair[1]))  #172 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairWithSeparator)  #160 (line in Coconut source)


class _coconut_union_UpdateCommentPolicy(_coconut.union_base):  #179 (line in Coconut source)
    """
    data UpdateCommentPolicy = CommentPolicyNone | CommentPolicyAddFieldComment
        | CommentPolicyAddDefaultComment (Seq Text)
    -- which comment new fields get
    """  #184 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    if TYPE_CHECKING:  #179 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CommentPolicyNone], _coconut.typing.Type[CommentPolicyAddFieldComment], _coconut.typing.Type[CommentPolicyAddDefaultComment]], ...]]'  #179 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UpdateCommentPolicy]]'  #179 (line in Coconut source)
    else:  #179 (line in Coconut source)
        _coconut_union_variants = ('CommentPolicyNone', 'CommentPolicyAddFieldComment', 'CommentPolicyAddDefaultComment')  #179 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_UpdateCommentPolicy = _coconut.class_named(_coconut_py_str('UpdateCommentPolicy'))(_coconut_union_UpdateCommentPolicy)  #179 (line in Coconut source)
class CommentPolicyNone(_coconut_union_UpdateCommentPolicy, _coconut.collections.namedtuple("CommentPolicyNone", ()), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ()  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)

class CommentPolicyAddFieldComment(_coconut_union_UpdateCommentPolicy, _coconut.collections.namedtuple("CommentPolicyAddFieldComment", ()), _coconut.union_variant):  #186 (line in Coconut source)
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

class CommentPolicyAddDefaultComment(_coconut_union_UpdateCommentPolicy, _coconut.NamedTuple("CommentPolicyAddDefaultComment", [("lines", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('lines',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        lines: _coconut.typing.Sequence[str]  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines',))  #187 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    UpdateCommentPolicy: _coconut.typing.TypeAlias = CommentPolicyNone | CommentPolicyAddFieldComment | CommentPolicyAddDefaultComment  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    _coconut_union_UpdateCommentPolicy.__union_variants__ = (CommentPolicyNone, CommentPolicyAddFieldComment, CommentPolicyAddDefaultComment)  #179 (line in Coconut source)
    _coconut_union_UpdateCommentPolicy.__union__ = _coconut_union_UpdateCommentPolicy  #179 (line in Coconut source)
    UpdateCommentPolicy = _coconut_union_UpdateCommentPolicy  #179 (line in Coconut source)

class UpdatePolicy(_coconut.NamedTuple("UpdatePolicy", [("updateAddOptionalFields", 'bool'), ("updateIgnoreExtraneousFields", 'bool'), ("updateGeneratedCommentPolicy", 'UpdateCommentPolicy')])):  #190 (line in Coconut source)
    """
    data UpdatePolicy = UpdatePolicy {updateAddOptionalFields, updateIgnoreExtraneousFields :: Bool,
        updateGeneratedCommentPolicy :: UpdateCommentPolicy}
    -- are optional fields that the file doesn't have added, and are fields that aren't known kept?
    """  #199 (line in Coconut source)


    #: defaultUpdatePolicy :: UpdatePolicy
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('updateAddOptionalFields', 'updateIgnoreExtraneousFields', 'updateGeneratedCommentPolicy')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        updateAddOptionalFields: bool  #190 (line in Coconut source)
        updateIgnoreExtraneousFields: bool  #190 (line in Coconut source)
        updateGeneratedCommentPolicy: UpdateCommentPolicy  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (updateAddOptionalFields, updateIgnoreExtraneousFields, updateGeneratedCommentPolicy,) = _coconut.data_field_getters(3)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
    def __new__(cls,  #190 (line in Coconut source)
        updateAddOptionalFields: bool=False,  #191 (line in Coconut source)
        updateIgnoreExtraneousFields: bool=True,  #192 (line in Coconut source)
        updateGeneratedCommentPolicy: UpdateCommentPolicy=CommentPolicyNone()):  #193 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (updateAddOptionalFields, updateIgnoreExtraneousFields, updateGeneratedCommentPolicy))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #190 (line in Coconut source)
        _field_defaults = {"updateAddOptionalFields": __new__.__defaults__[0], "updateIgnoreExtraneousFields": __new__.__defaults__[1], "updateGeneratedCommentPolicy": __new__.__defaults__[2]}  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('updateAddOptionalFields', 'updateIgnoreExtraneousFields', 'updateGeneratedCommentPolicy'))  #190 (line in Coconut source)

defaultUpdatePolicy = UpdatePolicy()  #203 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #206 (line in Coconut source)
if TYPE_CHECKING:  #206 (line in Coconut source)
    class _coconut_data_fields_Ini(_coconut.typing.Tuple['T.List[Section]', '_coconut_typevar_S_0', '_coconut_typevar_S_0', 'Maybe[RawIni]', 'UpdatePolicy'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #206 (line in Coconut source)
        __match_args__ = ('spec', 'current', 'default', 'last', 'policy')  #206 (line in Coconut source)
        def __new__(cls,  #206 (line in Coconut source)
            spec: 'T.List[Section]',  #207 (line in Coconut source)
            current: '_coconut_typevar_S_0',  #208 (line in Coconut source)
            default: '_coconut_typevar_S_0',  #209 (line in Coconut source)
            last: 'Maybe[RawIni]',  #210 (line in Coconut source)
            policy: 'UpdatePolicy'):  #211 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #206 (line in Coconut source)
        @_coconut.property  #206 (line in Coconut source)
        def spec(self) -> 'T.List[Section]':  #206 (line in Coconut source)
            raise _coconut.NotImplementedError()  #206 (line in Coconut source)
        @_coconut.property  #206 (line in Coconut source)
        def current(self) -> '_coconut_typevar_S_0':  #206 (line in Coconut source)
            raise _coconut.NotImplementedError()  #206 (line in Coconut source)
        @_coconut.property  #206 (line in Coconut source)
        def default(self) -> '_coconut_typevar_S_0':  #206 (line in Coconut source)
            raise _coconut.NotImplementedError()  #206 (line in Coconut source)
        @_coconut.property  #206 (line in Coconut source)
        def last(self) -> 'Maybe[RawIni]':  #206 (line in Coconut source)
            raise _coconut.NotImplementedError()  #206 (line in Coconut source)
        @_coconut.property  #206 (line in Coconut source)
        def policy(self) -> 'UpdatePolicy':  #206 (line in Coconut source)
            raise _coconut.NotImplementedError()  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    class _coconut_data_fields_Ini(_coconut.NamedTuple("Ini", [("spec", 'T.List[Section]'), ("current", '_coconut_typevar_S_0'), ("default", '_coconut_typevar_S_0'), ("last", 'Maybe[RawIni]'), ("policy", 'UpdatePolicy')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #206 (line in Coconut source)
        __slots__ = ()  #206 (line in Coconut source)
class Ini(_coconut_data_fields_Ini[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #206 (line in Coconut source)
    """data Ini s -- a value, its description, and the file that it was read from"""  #213 (line in Coconut source)


    __slots__ = ()  #206 (line in Coconut source)
    _coconut_is_data = True  #206 (line in Coconut source)
    __match_args__ = ('spec', 'current', 'default', 'last', 'policy')  #206 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #206 (line in Coconut source)
    def __eq__(self, other):  #206 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #206 (line in Coconut source)
    def __hash__(self):  #206 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #206 (line in Coconut source)
    if not TYPE_CHECKING:  #206 (line in Coconut source)
        spec: T.List[Section]  #206 (line in Coconut source)
        current: _coconut_typevar_S_0  #206 (line in Coconut source)
        default: _coconut_typevar_S_0  #206 (line in Coconut source)
        last: Maybe[RawIni]  #206 (line in Coconut source)
        policy: UpdatePolicy  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #206 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #206 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #206 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec, current, default, last, policy,) = _coconut.data_field_getters(5)  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #206 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec', 'current', 'default', 'last', 'policy'))  #206 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #216 (line in Coconut source)

def ini(default: _coconut_typevar_S_1, spec: _coconut.typing.Iterable[Section]) -> Ini[_coconut_typevar_S_1]:  #216 (line in Coconut source)
    """ini :: s -> IniSpec s () -> Ini s"""  #217 (line in Coconut source)
    return Ini(list(spec), default, default, nothing, defaultUpdatePolicy)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ini)  #216 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #221 (line in Coconut source)

def getIniValue(file: Ini[_coconut_typevar_S_2]) -> _coconut_typevar_S_2:  #221 (line in Coconut source)
    """getIniValue :: Ini s -> s"""  #222 (line in Coconut source)
    return file.current  #223 (line in Coconut source)


#: iniValueL :: Lens' (Ini s) s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getIniValue)  #221 (line in Coconut source)


iniValueL = lens_field("current")  #227 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def setIniUpdatePolicy(policy: UpdatePolicy, file: Ini[_coconut_typevar_S_3]) -> Ini[_coconut_typevar_S_3]:  #230 (line in Coconut source)
    """setIniUpdatePolicy :: UpdatePolicy -> Ini s -> Ini s"""  #231 (line in Coconut source)
    return _coconut_tail_call_of(file._replace)(policy=policy)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIniUpdatePolicy)  #230 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def getRawIni(file: Ini[T.Any]) -> RawIni:  #235 (line in Coconut source)
    """getRawIni :: Ini s -> RawIni"""  #236 (line in Coconut source)
    _coconut_case_match_to_0 = file.last  #237 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #238 (line in Coconut source)
    if TYPE_CHECKING:  #238 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #238 (line in Coconut source)
        _coconut_match_set_name_raw = _coconut.unmatched  #238 (line in Coconut source)
        raw = _coconut.unmatched  #238 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #238 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #238 (line in Coconut source)
            _coconut_match_set_name_raw = _coconut_match_temp_0[0]  #238 (line in Coconut source)
            _coconut_case_match_check_0 = True  #238 (line in Coconut source)
    if _coconut_case_match_check_0:  #238 (line in Coconut source)
        raw = _coconut_match_set_name_raw  #238 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #238 (line in Coconut source)
        return raw  #238 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #239 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #239 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #239 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #239 (line in Coconut source)
                _coconut_case_match_check_0 = True  #239 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #239 (line in Coconut source)
            return _coconut_tail_call_of(RawIni)([(  #239 (line in Coconut source)
                    part.name,  #241 (line in Coconut source)
                    IniSection(  #242 (line in Coconut source)
                        part.name.actualText,  #243 (line in Coconut source)
                        [_written(f, file.current) for f in part.fields]))  #244 (line in Coconut source)
                for part in file.spec])  #247 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #237 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #237 (line in Coconut source)
                _coconut.match_already_handled()  #237 (line in Coconut source)
            else:  #237 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #237 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #237 (line in Coconut source)

    raise _coconut_MatchError('match file.last:', _coconut_case_match_to_0)  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRawIni)  #235 (line in Coconut source)


def _written(f: Field, value: T.Any) -> (_coconut.typing.Tuple[NormalizedText, IniValue]):  #251 (line in Coconut source)
    description = f.description  #252 (line in Coconut source)
    emitted = _emitted(f, value)  #253 (line in Coconut source)
    _coconut_case_match_to_1 = (description.fdDummy, emitted)  #254 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #255 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #255 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #255 (line in Coconut source)
            _coconut_match_set_name_dummy = _coconut.unmatched  #255 (line in Coconut source)
            dummy = _coconut.unmatched  #255 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #255 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_1[0]  #255 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #255 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #255 (line in Coconut source)
                    _coconut_match_set_name_dummy = _coconut_match_temp_3[0]  #255 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #255 (line in Coconut source)
        if _coconut_case_match_check_1:  #255 (line in Coconut source)
            dummy = _coconut_match_set_name_dummy  #255 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #255 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(dummy), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #255 (line in Coconut source)
        shown = " " + dummy  #255 (line in Coconut source)
    else:  #256 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #256 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #256 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1])  #256 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #256 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #256 (line in Coconut source)
                x = _coconut.unmatched  #256 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #256 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_1[1]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #256 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #256 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #256 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #256 (line in Coconut source)
            if _coconut_case_match_check_1:  #256 (line in Coconut source)
                x = _coconut_match_set_name_x  #256 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #256 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #256 (line in Coconut source)
            shown = " " + x  #256 (line in Coconut source)
        else:  #257 (line in Coconut source)
            shown = " "  #257 (line in Coconut source)
    return description.fdName, IniValue(  #258 (line in Coconut source)
        0,  #259 (line in Coconut source)
        description.fdName.actualText,  #260 (line in Coconut source)
        shown,  #261 (line in Coconut source)
        _comments(description.fdComment),  #262 (line in Coconut source)
        f.isMaybe)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #251 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def _emitted(f: Field, value: T.Any) -> Maybe[str]:  #267 (line in Coconut source)
    found = view(f.fieldLens, value)  #268 (line in Coconut source)
    if f.isMaybe:  #271 (line in Coconut source)
        return _coconut_tail_call_of(found.__fmap__)(f.description.fdValue.fvEmit)  #270 (line in Coconut source)
    return _coconut_tail_call_of(Just)(f.description.fdValue.fvEmit(found))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emitted)  #267 (line in Coconut source)


def _comments(lines: _coconut.typing.Sequence[str]) -> T.List[BlankLine]:  #276 (line in Coconut source)
    return [CommentLine("#", " " + line) for line in lines]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comments)  #276 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def serializeIni(file: Ini[T.Any]) -> str:  #281 (line in Coconut source)
    """serializeIni :: Ini s -> Text -- if it was read, just as it was, apart from what was updated"""  #282 (line in Coconut source)
    return _coconut_tail_call_of(printRawIni)(getRawIni(file))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeIni)  #281 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def parseIni(contents: str, file: Ini[_coconut_typevar_S_4]) -> Either[str, Ini[_coconut_typevar_S_4]]:  #286 (line in Coconut source)
    """parseIni :: Text -> Ini s -> Either String (Ini s)"""  #287 (line in Coconut source)
    return _coconut_tail_call_of(parseRawIni(contents).__bind__)(lambda raw: reduce(  #288 (line in Coconut source)
        lambda so_far, part: so_far.__bind__(_coconut_partial(_parse_section, part, raw)),  #289 (line in Coconut source)
        file.spec,  #290 (line in Coconut source)
        Right(file.current)  #291 (line in Coconut source)
        ).__fmap__(lambda value: file._replace(current=value, last=Just(raw))))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIni)  #286 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _parse_section(part: Section, raw: RawIni, value: T.Any) -> Either[str, T.Any]:  #295 (line in Coconut source)
    _coconut_case_match_to_2 = dict(reversed(raw.fromRawIni)).get(part.name, None)  #296 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #297 (line in Coconut source)
    if TYPE_CHECKING:  #297 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #297 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #297 (line in Coconut source)
        _coconut_case_match_check_2 = True  #297 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #297 (line in Coconut source)
        if part.isOptional:  #297 (line in Coconut source)
            return _coconut_tail_call_of(Right)(value)  #297 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #297 (line in Coconut source)
            f"Unable to find section {show(part.name.normalizedText)}")  #298 (line in Coconut source)
    if TYPE_CHECKING:  #300 (line in Coconut source)
        found = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #300 (line in Coconut source)
        assert _coconut_case_match_to_2 is not None  #300 (line in Coconut source)
    found = _coconut_case_match_to_2  #300 (line in Coconut source)
    return reduce(  #300 (line in Coconut source)
        lambda so_far, f: so_far.__bind__(  #301 (line in Coconut source)
            _coconut_partial(_parse_field, f, dict(reversed(found.isVals)))),  #302 (line in Coconut source)
        part.fields,  #304 (line in Coconut source)
        Right(value))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_section)  #295 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _parse_field(  #309 (line in Coconut source)
    f: Field,  #310 (line in Coconut source)
    values: T.Dict[NormalizedText, IniValue],  #311 (line in Coconut source)
    value: T.Any  #312 (line in Coconut source)
    ) -> Either[str, T.Any]:  #313 (line in Coconut source)
    name, reader = f.description.fdName, f.description.fdValue  #314 (line in Coconut source)
    if name in values:  #315 (line in Coconut source)
        return _coconut_tail_call_of(reader.fvParse(values[name].vValue.strip()).__fmap__)(  #316 (line in Coconut source)
            lambda x: set(f.fieldLens, Just(x) if f.isMaybe else x, value))  #317 (line in Coconut source)
    if f.isMaybe:  #319 (line in Coconut source)
        return _coconut_tail_call_of(Right)(set(f.fieldLens, nothing, value))  #319 (line in Coconut source)
    if (f.description.fdSkipIfMissing):  #320 (line in Coconut source)
        return _coconut_tail_call_of(Right)(value)  #319 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"Unable to find field {show(name.normalizedText)}")  #321 (line in Coconut source)


# Updating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #309 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def updateIni(value: _coconut_typevar_S_5, file: Ini[_coconut_typevar_S_5]) -> Ini[_coconut_typevar_S_5]:  #327 (line in Coconut source)
    """
    updateIni :: s -> Ini s -> Ini s
    -- a field that's still the same is left as it was written, and one that
    --  the file doesn't have is added if it isn't the default (what config-ini
    --  loses, the comments before a field that has changed, is kept)
    """  #333 (line in Coconut source)
    parts = {part.name: part for part in file.spec}  #334 (line in Coconut source)
    raw = getRawIni(file).fromRawIni  #335 (line in Coconut source)
    names = {name for name, _ in raw}  #336 (line in Coconut source)
    unknown = [name.actualText for name in names if name not in parts]  #337 (line in Coconut source)
    if unknown:  #338 (line in Coconut source)
        raise ValueError(f"Unexpected top-level section: {unknown[0]!r}")  #339 (line in Coconut source)
    added = [  #340 (line in Coconut source)
        (part.name, IniSection(part.name.actualText, new))  #341 (line in Coconut source)
        for part in file.spec  #342 (line in Coconut source)
        if part.name not in names  #343 (line in Coconut source)
        for new in [_new_fields(part, value, file),]  #344 (line in Coconut source)
        if new]  #345 (line in Coconut source)
    return _coconut_tail_call_of(file._replace)(current=value, last=Just(RawIni([  #347 (line in Coconut source)
        (name, found._replace(isVals=_updated(parts[name], found, value, file.policy)))  #348 (line in Coconut source)
        for name, found in raw  #349 (line in Coconut source)
        ] + added)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateIni)  #327 (line in Coconut source)


def _new_fields(  #353 (line in Coconut source)
    part: Section,  #354 (line in Coconut source)
    value: T.Any,  #355 (line in Coconut source)
    file: Ini[T.Any]  #356 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[NormalizedText, IniValue])]:  #357 (line in Coconut source)
    return [_new_value(f, x, file.policy)  #358 (line in Coconut source)
        for f in part.fields  #359 (line in Coconut source)
        for x in (maybe)([], lambda x: [x,], _emitted(f, value))  #360 (line in Coconut source)
        if f.isMaybe or file.policy.updateAddOptionalFields or (  #361 (line in Coconut source)
            view(f.fieldLens, value) != view(f.fieldLens, file.default))]  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_fields)  #353 (line in Coconut source)


def _new_value(  #367 (line in Coconut source)
    f: Field,  #368 (line in Coconut source)
    emitted: str,  #369 (line in Coconut source)
    policy: UpdatePolicy) -> (  #370 (line in Coconut source)
    _coconut.typing.Tuple[NormalizedText, IniValue]):  #371 (line in Coconut source)
    _coconut_case_match_to_3 = policy.updateGeneratedCommentPolicy  #372 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #373 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #373 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyNone):  #373 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is CommentPolicyNone and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, CommentPolicyNone, 'CommentPolicyNone', 0)  #373 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #373 (line in Coconut source)
            _coconut_case_match_check_3 = True  #373 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #373 (line in Coconut source)
        if TYPE_CHECKING:  #373 (line in Coconut source)
            assert _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyNone)  #373 (line in Coconut source)
        lines = ()  #373 (line in Coconut source)
    else:  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #374 (line in Coconut source)
            assert not _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyNone)  #374 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyAddFieldComment):  #374 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is CommentPolicyAddFieldComment and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, CommentPolicyAddFieldComment, 'CommentPolicyAddFieldComment', 0)  #374 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #374 (line in Coconut source)
                _coconut_case_match_check_3 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                assert _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyAddFieldComment)  #374 (line in Coconut source)
            lines = f.description.fdComment  #374 (line in Coconut source)
        else:  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #375 (line in Coconut source)
                assert not _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyAddFieldComment)  #375 (line in Coconut source)
                _coconut_match_set_name_default = _coconut.unmatched  #375 (line in Coconut source)
                default = _coconut.unmatched  #375 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyAddDefaultComment):  #375 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is CommentPolicyAddDefaultComment and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, CommentPolicyAddDefaultComment, 'CommentPolicyAddDefaultComment', 1)  #375 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #375 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_8[0]  #375 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #375 (line in Coconut source)
            if _coconut_case_match_check_3:  #375 (line in Coconut source)
                default = _coconut_match_set_name_default  #375 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #375 (line in Coconut source)
                if TYPE_CHECKING:  #375 (line in Coconut source)
                    assert _coconut.isinstance(policy.updateGeneratedCommentPolicy, CommentPolicyAddDefaultComment)  #375 (line in Coconut source)
                lines = default  #375 (line in Coconut source)
            else:  #372 (line in Coconut source)
                if TYPE_CHECKING:  #372 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #372 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyNone) or _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyAddFieldComment) or _coconut.isinstance(_coconut_case_match_to_3, CommentPolicyAddDefaultComment):  #372 (line in Coconut source)
                        _coconut.match_already_handled()  #372 (line in Coconut source)
                    else:  #372 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #372 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #372 (line in Coconut source)

                if _coconut_case_match_check_3 is False:  #372 (line in Coconut source)
                    raise _coconut_MatchError('lines = match policy.updateGeneratedCommentPolicy:', _coconut_case_match_to_3)  #372 (line in Coconut source)

    name = f.description.fdName  #376 (line in Coconut source)
    return (  #377 (line in Coconut source)
        name, IniValue(0, name.actualText, " " + emitted, _comments(lines), False, "="))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_value)  #367 (line in Coconut source)


def _updated(  #382 (line in Coconut source)
    part: Section,  #383 (line in Coconut source)
    found: IniSection,  #384 (line in Coconut source)
    value: T.Any,  #385 (line in Coconut source)
    policy: UpdatePolicy  #386 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[NormalizedText, IniValue])]:  #387 (line in Coconut source)
    fields = {f.description.fdName: f for f in part.fields}  #388 (line in Coconut source)

    @_coconut_tco  #390 (line in Coconut source)
    def kept(name: NormalizedText, old: IniValue) -> T.List[(_coconut.typing.Tuple[NormalizedText, IniValue])]:  #390 (line in Coconut source)
        if name not in fields:  #391 (line in Coconut source)
            if policy.updateIgnoreExtraneousFields:  #392 (line in Coconut source)
                return [(name, old),]  #393 (line in Coconut source)
            raise ValueError(f"Unexpected field: {name.actualText!r}")  #394 (line in Coconut source)
        f = fields[name]  #395 (line in Coconut source)
        now = view(f.fieldLens, value)  #396 (line in Coconut source)
        parsed = f.description.fdValue.fvParse(old.vValue.strip())  #397 (line in Coconut source)
        if (parsed.__fmap__(Just) if f.isMaybe else parsed) == Right(now):  #398 (line in Coconut source)
            return [(name, old),]  #399 (line in Coconut source)
        return _coconut_tail_call_of((maybe))(  #400 (line in Coconut source)
            [], lambda x: [(name, old._replace(vValue=" " + x)),],  #401 (line in Coconut source)
            _emitted(f, value))  #400 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(kept, None, lambda: {"NormalizedText": lambda: NormalizedText, "IniValue": lambda: IniValue, "T": lambda: T, "_coconut": lambda: _coconut})  #390 (line in Coconut source)


    present = {name for name, _ in found.isVals}  #404 (line in Coconut source)
    return [entry for name, old in found.isVals for entry in kept(name, old)] + [  #405 (line in Coconut source)
        _new_value(f, x, policy)  #406 (line in Coconut source)
        for name, f in fields.items()  #407 (line in Coconut source)
        if name not in present and (  #408 (line in Coconut source)
            policy.updateAddOptionalFields  #409 (line in Coconut source)
            or (f.isMaybe and not f.description.fdSkipIfMissing))  #410 (line in Coconut source)
        for x in (maybe)([], lambda x: [x,], _emitted(f, value))]  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #382 (line in Coconut source)


__all__ = [  #416 (line in Coconut source)
    "FieldValue",  #417 (line in Coconut source)
    "FieldDescription",  #418 (line in Coconut source)
    "Field",  #419 (line in Coconut source)
    "Section",  #420 (line in Coconut source)
    "field",  #421 (line in Coconut source)
    "section",  #422 (line in Coconut source)
    "allOptional",  #423 (line in Coconut source)
    "comment",  #424 (line in Coconut source)
    "placeholderValue",  #425 (line in Coconut source)
    "optional",  #426 (line in Coconut source)
    "text",  #427 (line in Coconut source)
    "string",  #428 (line in Coconut source)
    "bool_",  #429 (line in Coconut source)
    "flag",  #430 (line in Coconut source)
    "readable",  #431 (line in Coconut source)
    "number",  #432 (line in Coconut source)
    "listWithSeparator",  #433 (line in Coconut source)
    "pairWithSeparator",  #434 (line in Coconut source)
    "UpdateCommentPolicy",  #435 (line in Coconut source)
    "UpdatePolicy",  #436 (line in Coconut source)
    "defaultUpdatePolicy",  #437 (line in Coconut source)
    "Ini",  #438 (line in Coconut source)
    "ini",  #439 (line in Coconut source)
    "getIniValue",  #440 (line in Coconut source)
    "iniValueL",  #441 (line in Coconut source)
    "setIniUpdatePolicy",  #442 (line in Coconut source)
    "getRawIni",  #443 (line in Coconut source)
    "serializeIni",  #444 (line in Coconut source)
    "parseIni",  #445 (line in Coconut source)
    "updateIni", "_coconut_op_U3c_U2e_U3d_U3e", "_coconut_op_U3c_U2e_U3d_U3f_U3e",  #446 (line in Coconut source)
    "CommentPolicyNone",  #449 (line in Coconut source)
    "CommentPolicyAddFieldComment",  #450 (line in Coconut source)
    "CommentPolicyAddDefaultComment"]  #451 (line in Coconut source)
