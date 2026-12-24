#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa6e2d633

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Data/XML/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.XML.Types (the xml-types package): what XML is made of, with references to
entities left as they are. Most programs want Text.XML's simpler types instead.

A Name can be given as a str wherever a function takes one, as "p", or, with its
namespace, as "{http://www.w3.org/1999/xhtml}p"; and it's equal to that str.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)


class Name(_coconut.typing.NamedTuple("Name", [("nameLocalName", 'str'), ("nameNamespace", 'Maybe[str]'), ("namePrefix", 'Maybe[str]')])):  #16 (line in Coconut source)
    """
    data Name = Name {nameLocalName :: Text, nameNamespace :: Maybe Text, namePrefix :: Maybe Text}
    -- the prefix is only how the namespace was written, so names that
    --  differ only in that are equal
    """  #25 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('nameLocalName', 'nameNamespace', 'namePrefix')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        nameLocalName: str  #16 (line in Coconut source)
        nameNamespace: Maybe[str]  #16 (line in Coconut source)
        namePrefix: Maybe[str]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nameLocalName, nameNamespace, namePrefix,) = _coconut.data_field_getters(3)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    def __new__(cls,  #16 (line in Coconut source)
        nameLocalName: str,  #17 (line in Coconut source)
        nameNamespace: Maybe[str]=nothing,  #18 (line in Coconut source)
        namePrefix: Maybe[str]=nothing):  #19 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (nameLocalName, nameNamespace, namePrefix))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #16 (line in Coconut source)
        _field_defaults = {"nameNamespace": __new__.__defaults__[0], "namePrefix": __new__.__defaults__[1]}  #16 (line in Coconut source)

    @staticmethod  #26 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def __fromString__(s: str) -> Name:  #27 (line in Coconut source)
        return _coconut_tail_call_of(toName)(s)  #27 (line in Coconut source)


    @property  #29 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def clark(self) -> str:  #30 (line in Coconut source)
        """The name as a str, with its namespace in braces."""  #31 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #32 (line in Coconut source)
            self.nameLocalName,  #33 (line in Coconut source)
            lambda namespace: f"{{{namespace}}}{self.nameLocalName}",  #34 (line in Coconut source)
            self.nameNamespace)  #35 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #38 (line in Coconut source)
        return self.clark == (other.clark if (isinstance)(other, Name) else other)  #39 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #41 (line in Coconut source)
        return not self == other  #41 (line in Coconut source)


    def __hash__(self) -> int:  #43 (line in Coconut source)
        return hash(self.clark)  #43 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #45 (line in Coconut source)
        return _sort_key(self) < _sort_key(toName(other))  #45 (line in Coconut source)

    def __le__(self, other: T.Any) -> bool:  #46 (line in Coconut source)
        return _sort_key(self) <= _sort_key(toName(other))  #46 (line in Coconut source)

    def __gt__(self, other: T.Any) -> bool:  #47 (line in Coconut source)
        return _sort_key(self) > _sort_key(toName(other))  #47 (line in Coconut source)

    def __ge__(self, other: T.Any) -> bool:  #48 (line in Coconut source)
        return _sort_key(self) >= _sort_key(toName(other))  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nameLocalName', 'nameNamespace', 'namePrefix'))  #48 (line in Coconut source)

def _sort_key(name: Name) -> (_coconut.typing.Tuple[str, str]):  #51 (line in Coconut source)
    return (maybe("", lambda uri: "x" + uri, name.nameNamespace), name.nameLocalName)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sort_key)  #51 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    def toName(name: _coconut.typing.Union[Name, str]) -> Name:  #54 (line in Coconut source)
        """
    toName :: String -> Name
    -- what Haskell does to a string literal that's used as a Name; names
    --  stay as they are
    """  #54 (line in Coconut source)

        if _coconut.isinstance(name, Name):  #61 (line in Coconut source)
            _coconut_case_name_0 = name  #61 (line in Coconut source)
            return _coconut_case_name_0  #61 (line in Coconut source)
        if not name.startswith("{"):  #62 (line in Coconut source)
            return Name(name)  #62 (line in Coconut source)
        namespace, brace, local = name[1:].partition("}")  #64 (line in Coconut source)
        if not brace:  #65 (line in Coconut source)
            raise ValueError(f"Invalid Clark notation: {name!r}")  #66 (line in Coconut source)
        return Name(local, Just(namespace))  #67 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": '_coconut.typing.Union[Name, str]', "return": 'Name'})  #54 (line in Coconut source)
    def toName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    toName :: String -> Name
    -- what Haskell does to a string literal that's used as a Name; names
    --  stay as they are
    """  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #61 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Name):  #61 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                name = _coconut_match_set_name_name  #61 (line in Coconut source)

                return name  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #62 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                name = _coconut_match_set_name_name  #62 (line in Coconut source)
                if not name.startswith("{"):  #62 (line in Coconut source)

                    return Name(name)  #62 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut_match_check_0 = False  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #63 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                name = _coconut_match_set_name_name  #63 (line in Coconut source)

                namespace, brace, local = name[1:].partition("}")  #64 (line in Coconut source)
                if not brace:  #65 (line in Coconut source)
                    raise ValueError(f"Invalid Clark notation: {name!r}")  #66 (line in Coconut source)
                return Name(local, Just(namespace))  #67 (line in Coconut source)



        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toName:', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




@deriving(Ord, Read)  #70 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Content'))  #71 (line in Coconut source)
class _coconut_union_Content(_coconut.union_base):  #71 (line in Coconut source)
    """
    data Content = ContentText Text | ContentEntity Text
    -- text, or the name of an entity that it's not known what it stands for
    """  #75 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    if TYPE_CHECKING:  #71 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentText], _coconut.typing.Type[ContentEntity]], ...]]'  #71 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #71 (line in Coconut source)
    else:  #71 (line in Coconut source)
        _coconut_union_variants = ('ContentText', 'ContentEntity')  #71 (line in Coconut source)
class ContentText(_coconut_union_Content, _coconut.typing.NamedTuple("ContentText", [("text", 'str')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('text',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        text: str  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #76 (line in Coconut source)
class ContentEntity(_coconut_union_Content, _coconut.typing.NamedTuple("ContentEntity", [("name", 'str')]), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('name',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        name: str  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #77 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    Content = ContentText | ContentEntity  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentText, ContentEntity)  #71 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #71 (line in Coconut source)
    Content = _coconut_union_Content  #71 (line in Coconut source)

@deriving(Ord, Read)  #80 (line in Coconut source)
class Instruction(_coconut.typing.NamedTuple("Instruction", [("instructionTarget", 'str'), ("instructionData", 'str')])):  #81 (line in Coconut source)
    """
    data Instruction = Instruction {instructionTarget :: Text, instructionData :: Text}
    -- <?target data?>
    """  #85 (line in Coconut source)


    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('instructionTarget', 'instructionData')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        instructionTarget: str  #81 (line in Coconut source)
        instructionData: str  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instructionTarget, instructionData,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instructionTarget', 'instructionData'))  #81 (line in Coconut source)

@deriving(Ord, Read)  #88 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Miscellaneous'))  #89 (line in Coconut source)
class _coconut_union_Miscellaneous(_coconut.union_base):  #89 (line in Coconut source)
    """
    data Miscellaneous = MiscInstruction Instruction | MiscComment Text
    -- what can be outside of the root element
    """  #93 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MiscInstruction], _coconut.typing.Type[MiscComment]], ...]]'  #89 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Miscellaneous]]'  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_union_variants = ('MiscInstruction', 'MiscComment')  #89 (line in Coconut source)
class MiscInstruction(_coconut_union_Miscellaneous, _coconut.typing.NamedTuple("MiscInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('instruction',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        instruction: Instruction  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #94 (line in Coconut source)
class MiscComment(_coconut_union_Miscellaneous, _coconut.typing.NamedTuple("MiscComment", [("comment", 'str')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('comment',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        comment: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #95 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    Miscellaneous = MiscInstruction | MiscComment  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _coconut_union_Miscellaneous.__union_variants__ = (MiscInstruction, MiscComment)  #89 (line in Coconut source)
    _coconut_union_Miscellaneous.__union__ = _coconut_union_Miscellaneous  #89 (line in Coconut source)
    Miscellaneous = _coconut_union_Miscellaneous  #89 (line in Coconut source)

@deriving(Ord, Read)  #98 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ExternalID'))  #99 (line in Coconut source)
class _coconut_union_ExternalID(_coconut.union_base):  #99 (line in Coconut source)
    """
    data ExternalID = SystemID Text | PublicID Text Text
    """  #102 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SystemID], _coconut.typing.Type[PublicID]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExternalID]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('SystemID', 'PublicID')  #99 (line in Coconut source)
class SystemID(_coconut_union_ExternalID, _coconut.typing.NamedTuple("SystemID", [("uri", 'str')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('uri',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        uri: str  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #103 (line in Coconut source)
class PublicID(_coconut_union_ExternalID, _coconut.typing.NamedTuple("PublicID", [("public", 'str'), ("uri", 'str')]), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('public', 'uri')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        public: str  #104 (line in Coconut source)
        uri: str  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (public, uri,) = _coconut.data_field_getters(2)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('public', 'uri'))  #104 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    ExternalID = SystemID | PublicID  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union_ExternalID.__union_variants__ = (SystemID, PublicID)  #99 (line in Coconut source)
    _coconut_union_ExternalID.__union__ = _coconut_union_ExternalID  #99 (line in Coconut source)
    ExternalID = _coconut_union_ExternalID  #99 (line in Coconut source)

@deriving(Ord, Read)  #107 (line in Coconut source)
class Doctype(_coconut.typing.NamedTuple("Doctype", [("doctypeName", 'str'), ("doctypeID", 'Maybe[ExternalID]')])):  #108 (line in Coconut source)
    """
    data Doctype = Doctype {doctypeName :: Text, doctypeID :: Maybe ExternalID}
    """  #111 (line in Coconut source)


    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('doctypeName', 'doctypeID')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        doctypeName: str  #108 (line in Coconut source)
        doctypeID: Maybe[ExternalID]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (doctypeName, doctypeID,) = _coconut.data_field_getters(2)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    def __new__(cls, doctypeName: str, doctypeID: Maybe[ExternalID]=nothing):  #108 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (doctypeName, doctypeID))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #108 (line in Coconut source)
        _field_defaults = {"doctypeID": __new__.__defaults__[0]}  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('doctypeName', 'doctypeID'))  #108 (line in Coconut source)

@deriving(Ord, Read)  #114 (line in Coconut source)
class Prologue(_coconut.typing.NamedTuple("Prologue", [("prologueBefore", '_coconut.typing.Sequence[Miscellaneous]'), ("prologueDoctype", 'Maybe[Doctype]'), ("prologueAfter", '_coconut.typing.Sequence[Miscellaneous]')])):  #115 (line in Coconut source)
    """
    data Prologue = Prologue {prologueBefore :: [Miscellaneous], prologueDoctype :: Maybe Doctype, prologueAfter :: [Miscellaneous]}
    """  #122 (line in Coconut source)


#: an element's attributes, in order
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('prologueBefore', 'prologueDoctype', 'prologueAfter')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        prologueBefore: _coconut.typing.Sequence[Miscellaneous]  #115 (line in Coconut source)
        prologueDoctype: Maybe[Doctype]  #115 (line in Coconut source)
        prologueAfter: _coconut.typing.Sequence[Miscellaneous]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prologueBefore, prologueDoctype, prologueAfter,) = _coconut.data_field_getters(3)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    def __new__(cls,  #115 (line in Coconut source)
        prologueBefore: _coconut.typing.Sequence[Miscellaneous]=(),  #116 (line in Coconut source)
        prologueDoctype: Maybe[Doctype]=nothing,  #117 (line in Coconut source)
        prologueAfter: _coconut.typing.Sequence[Miscellaneous]=()):  #118 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prologueBefore, prologueDoctype, prologueAfter))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #115 (line in Coconut source)
        _field_defaults = {"prologueBefore": __new__.__defaults__[0], "prologueDoctype": __new__.__defaults__[1], "prologueAfter": __new__.__defaults__[2]}  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prologueBefore', 'prologueDoctype', 'prologueAfter'))  #115 (line in Coconut source)

if TYPE_CHECKING:  #126 (line in Coconut source)
    Attributes = _coconut.TypeAliasType("Attributes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])]')  # type: _coconut.typing.TypeAlias  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    Attributes = _coconut_type_alias('Attributes', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])]', _coconut.globals())  #126 (line in Coconut source)



@deriving(Ord, Read)  #129 (line in Coconut source)
class Element(_coconut.typing.NamedTuple("Element", [("elementName", 'Name'), ("elementAttributes", 'Attributes'), ("elementNodes", '_coconut.typing.Sequence[Node]')])):  #130 (line in Coconut source)
    """
    data Element = Element {elementName :: Name, elementAttributes :: [(Name, [Content])], elementNodes :: [Node]}
    """  #137 (line in Coconut source)


    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('elementName', 'elementAttributes', 'elementNodes')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        elementName: Name  #130 (line in Coconut source)
        elementAttributes: Attributes  #130 (line in Coconut source)
        elementNodes: _coconut.typing.Sequence[Node]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elementName, elementAttributes, elementNodes,) = _coconut.data_field_getters(3)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    def __new__(cls,  #130 (line in Coconut source)
        elementName: Name,  #131 (line in Coconut source)
        elementAttributes: Attributes=(),  #132 (line in Coconut source)
        elementNodes: _coconut.typing.Sequence[Node]=()):  #133 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (elementName, elementAttributes, elementNodes))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #130 (line in Coconut source)
        _field_defaults = {"elementAttributes": __new__.__defaults__[0], "elementNodes": __new__.__defaults__[1]}  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elementName', 'elementAttributes', 'elementNodes'))  #130 (line in Coconut source)

@deriving(Ord, Read)  #140 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Node'))  #141 (line in Coconut source)
class _coconut_union_Node(_coconut.union_base):  #141 (line in Coconut source)
    """
    data Node = NodeElement Element | NodeInstruction Instruction | NodeContent Content | NodeComment Text
    """  #144 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NodeElement], _coconut.typing.Type[NodeInstruction], _coconut.typing.Type[NodeContent], _coconut.typing.Type[NodeComment]], ...]]'  #141 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        _coconut_union_variants = ('NodeElement', 'NodeInstruction', 'NodeContent', 'NodeComment')  #141 (line in Coconut source)
class NodeElement(_coconut_union_Node, _coconut.typing.NamedTuple("NodeElement", [("element", 'Element')]), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('element',)  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        element: Element  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #145 (line in Coconut source)
class NodeInstruction(_coconut_union_Node, _coconut.typing.NamedTuple("NodeInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('instruction',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        instruction: Instruction  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #146 (line in Coconut source)
class NodeContent(_coconut_union_Node, _coconut.typing.NamedTuple("NodeContent", [("content", 'Content')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('content',)  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        content: Content  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #147 (line in Coconut source)
class NodeComment(_coconut_union_Node, _coconut.typing.NamedTuple("NodeComment", [("comment", 'str')]), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('comment',)  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        comment: str  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #148 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    Node = NodeElement | NodeInstruction | NodeContent | NodeComment  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (NodeElement, NodeInstruction, NodeContent, NodeComment)  #141 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #141 (line in Coconut source)
    Node = _coconut_union_Node  #141 (line in Coconut source)

@deriving(Ord, Read)  #151 (line in Coconut source)
class Document(_coconut.typing.NamedTuple("Document", [("documentPrologue", 'Prologue'), ("documentRoot", 'Element'), ("documentEpilogue", '_coconut.typing.Sequence[Miscellaneous]')])):  #152 (line in Coconut source)
    """
    data Document = Document {documentPrologue :: Prologue, documentRoot :: Element, documentEpilogue :: [Miscellaneous]}
    """  #159 (line in Coconut source)


    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('documentPrologue', 'documentRoot', 'documentEpilogue')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        documentPrologue: Prologue  #152 (line in Coconut source)
        documentRoot: Element  #152 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (documentPrologue, documentRoot, documentEpilogue,) = _coconut.data_field_getters(3)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    def __new__(cls,  #152 (line in Coconut source)
        documentPrologue: Prologue,  #153 (line in Coconut source)
        documentRoot: Element,  #154 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]=()):  #155 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (documentPrologue, documentRoot, documentEpilogue))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #152 (line in Coconut source)
        _field_defaults = {"documentEpilogue": __new__.__defaults__[0]}  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('documentPrologue', 'documentRoot', 'documentEpilogue'))  #152 (line in Coconut source)

class _coconut_union_Event(_coconut.union_base):  #162 (line in Coconut source)
    """
    data Event
        = EventBeginDocument
        | EventEndDocument
        | EventBeginDoctype Text (Maybe ExternalID)
        | EventEndDoctype
        | EventInstruction Instruction
        | EventBeginElement Name [(Name, [Content])]
        | EventEndElement Name
        | EventContent Content
        | EventComment Text
        | EventCDATA Text
    -- a piece of a document that's read or written as a stream
    """  #176 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    if TYPE_CHECKING:  #162 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EventBeginDocument], _coconut.typing.Type[EventEndDocument], _coconut.typing.Type[EventBeginDoctype], _coconut.typing.Type[EventEndDoctype], _coconut.typing.Type[EventInstruction], _coconut.typing.Type[EventBeginElement], _coconut.typing.Type[EventEndElement], _coconut.typing.Type[EventContent], _coconut.typing.Type[EventComment], _coconut.typing.Type[EventCDATA]], ...]]'  #162 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Event]]'  #162 (line in Coconut source)
    else:  #162 (line in Coconut source)
        _coconut_union_variants = ('EventBeginDocument', 'EventEndDocument', 'EventBeginDoctype', 'EventEndDoctype', 'EventInstruction', 'EventBeginElement', 'EventEndElement', 'EventContent', 'EventComment', 'EventCDATA')  #162 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Event'))(_coconut_union_Event)  #162 (line in Coconut source)
class EventBeginDocument(_coconut_union_Event, _coconut.collections.namedtuple("EventBeginDocument", ()), _coconut.union_variant):  #177 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ()  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)

class EventEndDocument(_coconut_union_Event, _coconut.collections.namedtuple("EventEndDocument", ()), _coconut.union_variant):  #178 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ()  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)

class EventBeginDoctype(_coconut_union_Event, _coconut.typing.NamedTuple("EventBeginDoctype", [("name", 'str'), ("external", 'Maybe[ExternalID]')]), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('name', 'external')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        name: str  #179 (line in Coconut source)
        external: Maybe[ExternalID]  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, external,) = _coconut.data_field_getters(2)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'external'))  #179 (line in Coconut source)
class EventEndDoctype(_coconut_union_Event, _coconut.collections.namedtuple("EventEndDoctype", ()), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ()  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)

class EventInstruction(_coconut_union_Event, _coconut.typing.NamedTuple("EventInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('instruction',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        instruction: Instruction  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #181 (line in Coconut source)
class EventBeginElement(_coconut_union_Event, _coconut.typing.NamedTuple("EventBeginElement", [("name", 'Name'), ("attributes", 'Attributes')]), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('name', 'attributes')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        name: Name  #182 (line in Coconut source)
        attributes: Attributes  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes'))  #182 (line in Coconut source)
class EventEndElement(_coconut_union_Event, _coconut.typing.NamedTuple("EventEndElement", [("name", 'Name')]), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('name',)  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        name: Name  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #183 (line in Coconut source)
class EventContent(_coconut_union_Event, _coconut.typing.NamedTuple("EventContent", [("content", 'Content')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('content',)  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        content: Content  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #184 (line in Coconut source)
class EventComment(_coconut_union_Event, _coconut.typing.NamedTuple("EventComment", [("comment", 'str')]), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('comment',)  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        comment: str  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #185 (line in Coconut source)
class EventCDATA(_coconut_union_Event, _coconut.typing.NamedTuple("EventCDATA", [("text", 'str')]), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('text',)  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        text: str  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #186 (line in Coconut source)


# Finding things in them. Each gives a list, so that they go together with (>=>):


if TYPE_CHECKING:  #162 (line in Coconut source)
    Event = EventBeginDocument | EventEndDocument | EventBeginDoctype | EventEndDoctype | EventInstruction | EventBeginElement | EventEndElement | EventContent | EventComment | EventCDATA  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    _coconut_union_Event.__union_variants__ = (EventBeginDocument, EventEndDocument, EventBeginDoctype, EventEndDoctype, EventInstruction, EventBeginElement, EventEndElement, EventContent, EventComment, EventCDATA)  #162 (line in Coconut source)
    _coconut_union_Event.__union__ = _coconut_union_Event  #162 (line in Coconut source)
    Event = _coconut_union_Event  #162 (line in Coconut source)

def isElement(node: Node) -> T.List[Element]:  #192 (line in Coconut source)
    """
    isElement :: Node -> [Element]
    """  #195 (line in Coconut source)
    return [node.element,] if (isinstance)(node, NodeElement) else []  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isElement)  #192 (line in Coconut source)


def isInstruction(node: Node) -> T.List[Instruction]:  #199 (line in Coconut source)
    """
    isInstruction :: Node -> [Instruction]
    """  #202 (line in Coconut source)
    return [node.instruction,] if (isinstance)(node, NodeInstruction) else []  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInstruction)  #199 (line in Coconut source)


def isContent(node: Node) -> T.List[Content]:  #206 (line in Coconut source)
    """
    isContent :: Node -> [Content]
    """  #209 (line in Coconut source)
    return [node.content,] if (isinstance)(node, NodeContent) else []  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isContent)  #206 (line in Coconut source)


def isComment(node: Node) -> T.List[str]:  #213 (line in Coconut source)
    """
    isComment :: Node -> [Text]
    """  #216 (line in Coconut source)
    return [node.comment,] if (isinstance)(node, NodeComment) else []  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isComment)  #213 (line in Coconut source)


def isNamed(name: _coconut.typing.Union[Name, str], element: Element) -> T.List[Element]:  #220 (line in Coconut source)
    """
    isNamed :: Name -> Element -> [Element]
    """  #223 (line in Coconut source)
    return [element,] if element.elementName == name else []  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNamed)  #220 (line in Coconut source)


def elementChildren(element: Element) -> T.List[Element]:  #227 (line in Coconut source)
    """
    elementChildren :: Element -> [Element]
    """  #230 (line in Coconut source)
    return [child for node in element.elementNodes for child in isElement(node)]  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementChildren)  #227 (line in Coconut source)


def elementContent(element: Element) -> T.List[Content]:  #234 (line in Coconut source)
    """
    elementContent :: Element -> [Content]
    """  #237 (line in Coconut source)
    return [content for node in element.elementNodes for content in isContent(node)]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementContent)  #234 (line in Coconut source)


def elementText(element: Element) -> T.List[str]:  #241 (line in Coconut source)
    """
    elementText :: Element -> [Text]
    """  #244 (line in Coconut source)
    return [text for content in elementContent(element) for text in _content_text(content)]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementText)  #241 (line in Coconut source)


def nodeChildren(node: Node) -> T.List[Node]:  #248 (line in Coconut source)
    """
    nodeChildren :: Node -> [Node]
    """  #251 (line in Coconut source)
    return [child for element in isElement(node) for child in element.elementNodes]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeChildren)  #248 (line in Coconut source)


def nodeContent(node: Node) -> T.List[Content]:  #255 (line in Coconut source)
    """
    nodeContent :: Node -> [Content]
    """  #258 (line in Coconut source)
    return [content for element in isElement(node) for content in elementContent(element)]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeContent)  #255 (line in Coconut source)


def nodeText(node: Node) -> T.List[str]:  #262 (line in Coconut source)
    """
    nodeText :: Node -> [Text]
    """  #265 (line in Coconut source)
    return [text for element in isElement(node) for text in elementText(element)]  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeText)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def hasAttribute(name: _coconut.typing.Union[Name, str], element: Element) -> T.List[Element]:  #269 (line in Coconut source)
    """
    hasAttribute :: Name -> Element -> [Element]
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(hasAttributeText)(name, const(True), element)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttribute)  #269 (line in Coconut source)


def hasAttributeText(  #276 (line in Coconut source)
    name: _coconut.typing.Union[Name, str],  #277 (line in Coconut source)
    pred: _coconut.typing.Callable[[str], bool],  #278 (line in Coconut source)
    element: Element  #279 (line in Coconut source)
    ) -> T.List[Element]:  #280 (line in Coconut source)
    """
    hasAttributeText :: Name -> (Text -> Bool) -> Element -> [Element]
    """  #283 (line in Coconut source)
    return [element,] if maybe(False, pred, attributeText(name, element)) else []  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttributeText)  #276 (line in Coconut source)


def attributeContent(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[_coconut.typing.Sequence[Content]]:  #287 (line in Coconut source)
    """
    attributeContent :: Name -> Element -> Maybe [Content]
    """  #290 (line in Coconut source)
    return _coconut_iter_getitem((_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #291 (line in Coconut source)
        (lambda: [Just(value) for key, value in element.elementAttributes if key == name],  #292 (line in Coconut source)
        lambda: [nothing,])))), 0)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeContent)  #287 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def attributeText(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[str]:  #297 (line in Coconut source)
    """
    attributeText :: Name -> Element -> Maybe Text
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_flat, attributeContent(name, element))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeText)  #297 (line in Coconut source)


if TYPE_CHECKING:  #304 (line in Coconut source)
    def _content_text(content: Content) -> T.List[str]:  #304 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #304 (line in Coconut source)
            if _coconut.isinstance(content, ContentText) or _coconut.isinstance(content, ContentEntity):  #304 (line in Coconut source)
                pass  #304 (line in Coconut source)
            else:  #304 (line in Coconut source)
                _coconut.match_must_be_total(content)  #304 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #306 (line in Coconut source)
            text = content.text  #306 (line in Coconut source)
            return [text,]  #306 (line in Coconut source)
        if _coconut.isinstance(content, ContentEntity):  #307 (line in Coconut source)
            name = content.name  #307 (line in Coconut source)
            return ["&", name, ";"]  #307 (line in Coconut source)


        raise _coconut.NotImplementedError  #304 (line in Coconut source)
else:  #304 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'Content', "return": 'T.List[str]'})  #304 (line in Coconut source)
    def _content_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #304 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
        if not _coconut_match_check_1:  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ContentText):  #306 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, ContentText, 'ContentText', 1)  #306 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_1 = True  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                text = _coconut_match_set_name_text  #306 (line in Coconut source)

                return [text,]  #306 (line in Coconut source)

        if not _coconut_match_check_1:  #307 (line in Coconut source)
            if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ContentEntity):  #307 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, ContentEntity, 'ContentEntity', 1)  #307 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #307 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_1 = True  #307 (line in Coconut source)
            if _coconut_match_check_1:  #307 (line in Coconut source)
                name = _coconut_match_set_name_name  #307 (line in Coconut source)

                return ["&", name, ";"]  #307 (line in Coconut source)



        if _coconut_match_check_1 is False:  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content_text:', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)




def _flat(contents: _coconut.typing.Iterable[Content]) -> str:  #310 (line in Coconut source)
    """Contents as text, where an entity is as it's written."""  #311 (line in Coconut source)
    return "".join((piece for content in contents for piece in _content_text(content)))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #310 (line in Coconut source)


__all__ = [  #315 (line in Coconut source)
    "Name",  #316 (line in Coconut source)
    "toName",  #317 (line in Coconut source)
    "Content",  #318 (line in Coconut source)
    "Instruction",  #319 (line in Coconut source)
    "Miscellaneous",  #320 (line in Coconut source)
    "ExternalID",  #321 (line in Coconut source)
    "Doctype",  #322 (line in Coconut source)
    "Prologue",  #323 (line in Coconut source)
    "Element",  #324 (line in Coconut source)
    "Node",  #325 (line in Coconut source)
    "Document",  #326 (line in Coconut source)
    "Event",  #327 (line in Coconut source)
    "isElement",  #328 (line in Coconut source)
    "isInstruction",  #329 (line in Coconut source)
    "isContent",  #330 (line in Coconut source)
    "isComment",  #331 (line in Coconut source)
    "isNamed",  #332 (line in Coconut source)
    "elementChildren",  #333 (line in Coconut source)
    "elementContent",  #334 (line in Coconut source)
    "elementText",  #335 (line in Coconut source)
    "nodeChildren",  #336 (line in Coconut source)
    "nodeContent",  #337 (line in Coconut source)
    "nodeText",  #338 (line in Coconut source)
    "hasAttribute",  #339 (line in Coconut source)
    "hasAttributeText",  #340 (line in Coconut source)
    "attributeContent",  #341 (line in Coconut source)
    "attributeText",  #342 (line in Coconut source)
    "Attributes",  #343 (line in Coconut source)
    "ContentText",  #344 (line in Coconut source)
    "ContentEntity",  #345 (line in Coconut source)
    "MiscInstruction",  #346 (line in Coconut source)
    "MiscComment",  #347 (line in Coconut source)
    "SystemID",  #348 (line in Coconut source)
    "PublicID",  #349 (line in Coconut source)
    "NodeElement",  #350 (line in Coconut source)
    "NodeInstruction",  #351 (line in Coconut source)
    "NodeContent",  #352 (line in Coconut source)
    "NodeComment",  #353 (line in Coconut source)
    "EventBeginDocument",  #354 (line in Coconut source)
    "EventEndDocument",  #355 (line in Coconut source)
    "EventBeginDoctype",  #356 (line in Coconut source)
    "EventEndDoctype",  #357 (line in Coconut source)
    "EventInstruction",  #358 (line in Coconut source)
    "EventBeginElement",  #359 (line in Coconut source)
    "EventEndElement",  #360 (line in Coconut source)
    "EventContent",  #361 (line in Coconut source)
    "EventComment",  #362 (line in Coconut source)
    "EventCDATA"]  #363 (line in Coconut source)
