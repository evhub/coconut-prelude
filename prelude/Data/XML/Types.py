#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a02dee3

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.util import deriving  #13 (line in Coconut source)


class Name(_coconut.typing.NamedTuple("Name", [("nameLocalName", 'str'), ("nameNamespace", 'Maybe[str]'), ("namePrefix", 'Maybe[str]')])):  #16 (line in Coconut source)
    """
    data Name = Name {nameLocalName :: Text, nameNamespace :: Maybe Text, namePrefix :: Maybe Text}
    -- the prefix is only how the namespace was written, so names that
    --  differ only in that are equal
    """  #21 (line in Coconut source)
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
    def __new__(cls, nameLocalName: str, nameNamespace: Maybe[str]=nothing, namePrefix: Maybe[str]=nothing):  #16 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (nameLocalName, nameNamespace, namePrefix))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #16 (line in Coconut source)
        _field_defaults = {"nameNamespace": __new__.__defaults__[0], "namePrefix": __new__.__defaults__[1]}  #16 (line in Coconut source)

    @staticmethod  #22 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def __fromString__(s: str) -> Name:  #23 (line in Coconut source)
        return _coconut_tail_call_of(toName)(s)  #23 (line in Coconut source)


    @property  #25 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def clark(self) -> str:  #26 (line in Coconut source)
        """The name as a str, with its namespace in braces."""  #27 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(self.nameLocalName, lambda namespace: f"{{{namespace}}}{self.nameLocalName}", self.nameNamespace)  #28 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #30 (line in Coconut source)
        return self.clark == (other.clark if (isinstance)(other, Name) else other)  #31 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #33 (line in Coconut source)
        return not self == other  #33 (line in Coconut source)


    def __hash__(self) -> int:  #35 (line in Coconut source)
        return hash(self.clark)  #35 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #37 (line in Coconut source)
        return _sort_key(self) < _sort_key(toName(other))  #37 (line in Coconut source)

    def __le__(self, other: T.Any) -> bool:  #38 (line in Coconut source)
        return _sort_key(self) <= _sort_key(toName(other))  #38 (line in Coconut source)

    def __gt__(self, other: T.Any) -> bool:  #39 (line in Coconut source)
        return _sort_key(self) > _sort_key(toName(other))  #39 (line in Coconut source)

    def __ge__(self, other: T.Any) -> bool:  #40 (line in Coconut source)
        return _sort_key(self) >= _sort_key(toName(other))  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nameLocalName', 'nameNamespace', 'namePrefix'))  #40 (line in Coconut source)

def _sort_key(name: Name) -> (_coconut.typing.Tuple[str, str]):  #43 (line in Coconut source)
    return (maybe("", lambda uri: "x" + uri, name.nameNamespace), name.nameLocalName)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sort_key)  #43 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    def toName(name: _coconut.typing.Union[Name, str]) -> Name:  #46 (line in Coconut source)
        """
    toName :: String -> Name
    -- what Haskell does to a string literal that's used as a Name; names
    --  stay as they are
    """  #46 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": '_coconut.typing.Union[Name, str]', "return": 'Name'})  #46 (line in Coconut source)
    def toName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """
    toName :: String -> Name
    -- what Haskell does to a string literal that's used as a Name; names
    --  stay as they are
    """  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #46 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #53 (line in Coconut source)
                name = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #53 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Name):  #53 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                name = _coconut_match_set_name_name  #53 (line in Coconut source)

                return name  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #54 (line in Coconut source)
                name = _coconut_sentinel  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #54 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                name = _coconut_match_set_name_name  #54 (line in Coconut source)
                if not name.startswith("{"):  #54 (line in Coconut source)

                    return Name(name)  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_0 = False  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #55 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #55 (line in Coconut source)
                name = _coconut_sentinel  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #55 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                name = _coconut_match_set_name_name  #55 (line in Coconut source)

                namespace, brace, local = name[1:].partition("}")  #56 (line in Coconut source)
                if not brace:  #57 (line in Coconut source)
                    raise ValueError(f"Invalid Clark notation: {name!r}")  #58 (line in Coconut source)
                return Name(local, Just(namespace))  #59 (line in Coconut source)



        if _coconut_match_check_0 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toName:', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




class _coconut_union_Content(_coconut.union_base):  #62 (line in Coconut source)
    """
    data Content = ContentText Text | ContentEntity Text
    -- text, or the name of an entity that it's not known what it stands for
    """  #66 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentText], _coconut.typing.Type[ContentEntity]], ...]]'  #62 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        _coconut_union_variants = ('ContentText', 'ContentEntity')  #62 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #62 (line in Coconut source)
class ContentText(_coconut_union_Content, _coconut.typing.NamedTuple("ContentText", [("text", 'str')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('text',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        text: str  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #67 (line in Coconut source)
class ContentEntity(_coconut_union_Content, _coconut.typing.NamedTuple("ContentEntity", [("name", 'str')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('name',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        name: str  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #68 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    Content = ContentText | ContentEntity  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentText, ContentEntity)  #62 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #62 (line in Coconut source)
    Content = _coconut_union_Content  #62 (line in Coconut source)

class Instruction(_coconut.typing.NamedTuple("Instruction", [("instructionTarget", 'str'), ("instructionData", 'str')])):  #71 (line in Coconut source)
    """
    data Instruction = Instruction {instructionTarget :: Text, instructionData :: Text}
    -- <?target data?>
    """  #75 (line in Coconut source)


    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('instructionTarget', 'instructionData')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        instructionTarget: str  #71 (line in Coconut source)
        instructionData: str  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instructionTarget, instructionData,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instructionTarget', 'instructionData'))  #71 (line in Coconut source)

class _coconut_union_Miscellaneous(_coconut.union_base):  #78 (line in Coconut source)
    """
    data Miscellaneous = MiscInstruction Instruction | MiscComment Text
    -- what can be outside of the root element
    """  #82 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MiscInstruction], _coconut.typing.Type[MiscComment]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Miscellaneous]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('MiscInstruction', 'MiscComment')  #78 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Miscellaneous'))(_coconut_union_Miscellaneous)  #78 (line in Coconut source)
class MiscInstruction(_coconut_union_Miscellaneous, _coconut.typing.NamedTuple("MiscInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('instruction',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        instruction: Instruction  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #83 (line in Coconut source)
class MiscComment(_coconut_union_Miscellaneous, _coconut.typing.NamedTuple("MiscComment", [("comment", 'str')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('comment',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        comment: str  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #84 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    Miscellaneous = MiscInstruction | MiscComment  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_Miscellaneous.__union_variants__ = (MiscInstruction, MiscComment)  #78 (line in Coconut source)
    _coconut_union_Miscellaneous.__union__ = _coconut_union_Miscellaneous  #78 (line in Coconut source)
    Miscellaneous = _coconut_union_Miscellaneous  #78 (line in Coconut source)

class _coconut_union_ExternalID(_coconut.union_base):  #87 (line in Coconut source)
    """
    data ExternalID = SystemID Text | PublicID Text Text
    """  #90 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SystemID], _coconut.typing.Type[PublicID]], ...]]'  #87 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExternalID]]'  #87 (line in Coconut source)
    else:  #87 (line in Coconut source)
        _coconut_union_variants = ('SystemID', 'PublicID')  #87 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExternalID'))(_coconut_union_ExternalID)  #87 (line in Coconut source)
class SystemID(_coconut_union_ExternalID, _coconut.typing.NamedTuple("SystemID", [("uri", 'str')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('uri',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        uri: str  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #91 (line in Coconut source)
class PublicID(_coconut_union_ExternalID, _coconut.typing.NamedTuple("PublicID", [("public", 'str'), ("uri", 'str')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('public', 'uri')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        public: str  #92 (line in Coconut source)
        uri: str  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (public, uri,) = _coconut.data_field_getters(2)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('public', 'uri'))  #92 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    ExternalID = SystemID | PublicID  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    _coconut_union_ExternalID.__union_variants__ = (SystemID, PublicID)  #87 (line in Coconut source)
    _coconut_union_ExternalID.__union__ = _coconut_union_ExternalID  #87 (line in Coconut source)
    ExternalID = _coconut_union_ExternalID  #87 (line in Coconut source)

class Doctype(_coconut.typing.NamedTuple("Doctype", [("doctypeName", 'str'), ("doctypeID", 'Maybe[ExternalID]')])):  #95 (line in Coconut source)
    """
    data Doctype = Doctype {doctypeName :: Text, doctypeID :: Maybe ExternalID}
    """  #98 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('doctypeName', 'doctypeID')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        doctypeName: str  #95 (line in Coconut source)
        doctypeID: Maybe[ExternalID]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (doctypeName, doctypeID,) = _coconut.data_field_getters(2)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    def __new__(cls, doctypeName: str, doctypeID: Maybe[ExternalID]=nothing):  #95 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (doctypeName, doctypeID))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #95 (line in Coconut source)
        _field_defaults = {"doctypeID": __new__.__defaults__[0]}  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('doctypeName', 'doctypeID'))  #95 (line in Coconut source)

class Prologue(_coconut.typing.NamedTuple("Prologue", [("prologueBefore", '_coconut.typing.Sequence[Miscellaneous]'), ("prologueDoctype", 'Maybe[Doctype]'), ("prologueAfter", '_coconut.typing.Sequence[Miscellaneous]')])):  #101 (line in Coconut source)
    """
    data Prologue = Prologue {prologueBefore :: [Miscellaneous], prologueDoctype :: Maybe Doctype, prologueAfter :: [Miscellaneous]}
    """  #108 (line in Coconut source)


#: an element's attributes, in order
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('prologueBefore', 'prologueDoctype', 'prologueAfter')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        prologueBefore: _coconut.typing.Sequence[Miscellaneous]  #101 (line in Coconut source)
        prologueDoctype: Maybe[Doctype]  #101 (line in Coconut source)
        prologueAfter: _coconut.typing.Sequence[Miscellaneous]  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prologueBefore, prologueDoctype, prologueAfter,) = _coconut.data_field_getters(3)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    def __new__(cls,  #101 (line in Coconut source)
        prologueBefore: _coconut.typing.Sequence[Miscellaneous]=(),  #102 (line in Coconut source)
        prologueDoctype: Maybe[Doctype]=nothing,  #103 (line in Coconut source)
        prologueAfter: _coconut.typing.Sequence[Miscellaneous]=()):  #104 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prologueBefore, prologueDoctype, prologueAfter))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #101 (line in Coconut source)
        _field_defaults = {"prologueBefore": __new__.__defaults__[0], "prologueDoctype": __new__.__defaults__[1], "prologueAfter": __new__.__defaults__[2]}  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prologueBefore', 'prologueDoctype', 'prologueAfter'))  #101 (line in Coconut source)

if TYPE_CHECKING:  #112 (line in Coconut source)
    Attributes = _coconut.TypeAliasType("Attributes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])]')  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    Attributes = _coconut_type_alias('Attributes', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])]', _coconut.globals())  #112 (line in Coconut source)



class Element(_coconut.typing.NamedTuple("Element", [("elementName", 'Name'), ("elementAttributes", 'Attributes'), ("elementNodes", '_coconut.typing.Sequence[Node]')])):  #115 (line in Coconut source)
    """
    data Element = Element {elementName :: Name, elementAttributes :: [(Name, [Content])], elementNodes :: [Node]}
    """  #118 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('elementName', 'elementAttributes', 'elementNodes')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        elementName: Name  #115 (line in Coconut source)
        elementAttributes: Attributes  #115 (line in Coconut source)
        elementNodes: _coconut.typing.Sequence[Node]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elementName, elementAttributes, elementNodes,) = _coconut.data_field_getters(3)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    def __new__(cls, elementName: Name, elementAttributes: Attributes=(), elementNodes: _coconut.typing.Sequence[Node]=()):  #115 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (elementName, elementAttributes, elementNodes))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #115 (line in Coconut source)
        _field_defaults = {"elementAttributes": __new__.__defaults__[0], "elementNodes": __new__.__defaults__[1]}  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elementName', 'elementAttributes', 'elementNodes'))  #115 (line in Coconut source)

class _coconut_union_Node(_coconut.union_base):  #121 (line in Coconut source)
    """
    data Node = NodeElement Element | NodeInstruction Instruction | NodeContent Content | NodeComment Text
    """  #124 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NodeElement], _coconut.typing.Type[NodeInstruction], _coconut.typing.Type[NodeContent], _coconut.typing.Type[NodeComment]], ...]]'  #121 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #121 (line in Coconut source)
    else:  #121 (line in Coconut source)
        _coconut_union_variants = ('NodeElement', 'NodeInstruction', 'NodeContent', 'NodeComment')  #121 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #121 (line in Coconut source)
class NodeElement(_coconut_union_Node, _coconut.typing.NamedTuple("NodeElement", [("element", 'Element')]), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('element',)  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        element: Element  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #125 (line in Coconut source)
class NodeInstruction(_coconut_union_Node, _coconut.typing.NamedTuple("NodeInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('instruction',)  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        instruction: Instruction  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #126 (line in Coconut source)
class NodeContent(_coconut_union_Node, _coconut.typing.NamedTuple("NodeContent", [("content", 'Content')]), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('content',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        content: Content  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #127 (line in Coconut source)
class NodeComment(_coconut_union_Node, _coconut.typing.NamedTuple("NodeComment", [("comment", 'str')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('comment',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        comment: str  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #128 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    Node = NodeElement | NodeInstruction | NodeContent | NodeComment  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (NodeElement, NodeInstruction, NodeContent, NodeComment)  #121 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #121 (line in Coconut source)
    Node = _coconut_union_Node  #121 (line in Coconut source)

class Document(_coconut.typing.NamedTuple("Document", [("documentPrologue", 'Prologue'), ("documentRoot", 'Element'), ("documentEpilogue", '_coconut.typing.Sequence[Miscellaneous]')])):  #131 (line in Coconut source)
    """
    data Document = Document {documentPrologue :: Prologue, documentRoot :: Element, documentEpilogue :: [Miscellaneous]}
    """  #134 (line in Coconut source)


    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('documentPrologue', 'documentRoot', 'documentEpilogue')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        documentPrologue: Prologue  #131 (line in Coconut source)
        documentRoot: Element  #131 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (documentPrologue, documentRoot, documentEpilogue,) = _coconut.data_field_getters(3)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    def __new__(cls, documentPrologue: Prologue, documentRoot: Element, documentEpilogue: _coconut.typing.Sequence[Miscellaneous]=()):  #131 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (documentPrologue, documentRoot, documentEpilogue))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #131 (line in Coconut source)
        _field_defaults = {"documentEpilogue": __new__.__defaults__[0]}  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('documentPrologue', 'documentRoot', 'documentEpilogue'))  #131 (line in Coconut source)

class _coconut_union_Event(_coconut.union_base):  #137 (line in Coconut source)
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
    """  #151 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EventBeginDocument], _coconut.typing.Type[EventEndDocument], _coconut.typing.Type[EventBeginDoctype], _coconut.typing.Type[EventEndDoctype], _coconut.typing.Type[EventInstruction], _coconut.typing.Type[EventBeginElement], _coconut.typing.Type[EventEndElement], _coconut.typing.Type[EventContent], _coconut.typing.Type[EventComment], _coconut.typing.Type[EventCDATA]], ...]]'  #137 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Event]]'  #137 (line in Coconut source)
    else:  #137 (line in Coconut source)
        _coconut_union_variants = ('EventBeginDocument', 'EventEndDocument', 'EventBeginDoctype', 'EventEndDoctype', 'EventInstruction', 'EventBeginElement', 'EventEndElement', 'EventContent', 'EventComment', 'EventCDATA')  #137 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Event'))(_coconut_union_Event)  #137 (line in Coconut source)
class EventBeginDocument(_coconut_union_Event, _coconut.collections.namedtuple("EventBeginDocument", ()), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ()  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

class EventEndDocument(_coconut_union_Event, _coconut.collections.namedtuple("EventEndDocument", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

class EventBeginDoctype(_coconut_union_Event, _coconut.typing.NamedTuple("EventBeginDoctype", [("name", 'str'), ("external", 'Maybe[ExternalID]')]), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('name', 'external')  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        name: str  #154 (line in Coconut source)
        external: Maybe[ExternalID]  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, external,) = _coconut.data_field_getters(2)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'external'))  #154 (line in Coconut source)
class EventEndDoctype(_coconut_union_Event, _coconut.collections.namedtuple("EventEndDoctype", ()), _coconut.union_variant):  #155 (line in Coconut source)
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

class EventInstruction(_coconut_union_Event, _coconut.typing.NamedTuple("EventInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('instruction',)  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        instruction: Instruction  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #156 (line in Coconut source)
class EventBeginElement(_coconut_union_Event, _coconut.typing.NamedTuple("EventBeginElement", [("name", 'Name'), ("attributes", 'Attributes')]), _coconut.union_variant):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('name', 'attributes')  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        name: Name  #157 (line in Coconut source)
        attributes: Attributes  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes,) = _coconut.data_field_getters(2)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes'))  #157 (line in Coconut source)
class EventEndElement(_coconut_union_Event, _coconut.typing.NamedTuple("EventEndElement", [("name", 'Name')]), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('name',)  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        name: Name  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #158 (line in Coconut source)
class EventContent(_coconut_union_Event, _coconut.typing.NamedTuple("EventContent", [("content", 'Content')]), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('content',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        content: Content  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #159 (line in Coconut source)
class EventComment(_coconut_union_Event, _coconut.typing.NamedTuple("EventComment", [("comment", 'str')]), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('comment',)  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        comment: str  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #160 (line in Coconut source)
class EventCDATA(_coconut_union_Event, _coconut.typing.NamedTuple("EventCDATA", [("text", 'str')]), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('text',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        text: str  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #161 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    Event = EventBeginDocument | EventEndDocument | EventBeginDoctype | EventEndDoctype | EventInstruction | EventBeginElement | EventEndElement | EventContent | EventComment | EventCDATA  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    _coconut_union_Event.__union_variants__ = (EventBeginDocument, EventEndDocument, EventBeginDoctype, EventEndDoctype, EventInstruction, EventBeginElement, EventEndElement, EventContent, EventComment, EventCDATA)  #137 (line in Coconut source)
    _coconut_union_Event.__union__ = _coconut_union_Event  #137 (line in Coconut source)
    Event = _coconut_union_Event  #137 (line in Coconut source)

deriving("Ord", "Read")(ContentText, ContentEntity)  #164 (line in Coconut source)
deriving("Ord", "Read")(Instruction)  #165 (line in Coconut source)
deriving("Ord", "Read")(MiscInstruction, MiscComment)  #166 (line in Coconut source)
deriving("Ord", "Read")(SystemID, PublicID)  #167 (line in Coconut source)
deriving("Ord", "Read")(Doctype)  #168 (line in Coconut source)
deriving("Ord", "Read")(Prologue)  #169 (line in Coconut source)
deriving("Ord", "Read")(Element)  #170 (line in Coconut source)
deriving("Ord", "Read")(NodeElement, NodeInstruction, NodeContent, NodeComment)  #171 (line in Coconut source)
deriving("Ord", "Read")(Document)  #172 (line in Coconut source)


# Finding things in them. Each gives a list, so that they go together with (>=>):


def isElement(node: Node) -> T.List[Element]:  #178 (line in Coconut source)
    """
    isElement :: Node -> [Element]
    """  #181 (line in Coconut source)
    return [node.element,] if (isinstance)(node, NodeElement) else []  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isElement)  #178 (line in Coconut source)


def isInstruction(node: Node) -> T.List[Instruction]:  #185 (line in Coconut source)
    """
    isInstruction :: Node -> [Instruction]
    """  #188 (line in Coconut source)
    return [node.instruction,] if (isinstance)(node, NodeInstruction) else []  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInstruction)  #185 (line in Coconut source)


def isContent(node: Node) -> T.List[Content]:  #192 (line in Coconut source)
    """
    isContent :: Node -> [Content]
    """  #195 (line in Coconut source)
    return [node.content,] if (isinstance)(node, NodeContent) else []  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isContent)  #192 (line in Coconut source)


def isComment(node: Node) -> T.List[str]:  #199 (line in Coconut source)
    """
    isComment :: Node -> [Text]
    """  #202 (line in Coconut source)
    return [node.comment,] if (isinstance)(node, NodeComment) else []  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isComment)  #199 (line in Coconut source)


def isNamed(name: _coconut.typing.Union[Name, str], element: Element) -> T.List[Element]:  #206 (line in Coconut source)
    """
    isNamed :: Name -> Element -> [Element]
    """  #209 (line in Coconut source)
    return [element,] if element.elementName == name else []  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNamed)  #206 (line in Coconut source)


def elementChildren(element: Element) -> T.List[Element]:  #213 (line in Coconut source)
    """
    elementChildren :: Element -> [Element]
    """  #216 (line in Coconut source)
    return [child for node in element.elementNodes for child in isElement(node)]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementChildren)  #213 (line in Coconut source)


def elementContent(element: Element) -> T.List[Content]:  #220 (line in Coconut source)
    """
    elementContent :: Element -> [Content]
    """  #223 (line in Coconut source)
    return [content for node in element.elementNodes for content in isContent(node)]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementContent)  #220 (line in Coconut source)


def elementText(element: Element) -> T.List[str]:  #227 (line in Coconut source)
    """
    elementText :: Element -> [Text]
    """  #230 (line in Coconut source)
    return [text for content in elementContent(element) for text in _content_text(content)]  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementText)  #227 (line in Coconut source)


def nodeChildren(node: Node) -> T.List[Node]:  #234 (line in Coconut source)
    """
    nodeChildren :: Node -> [Node]
    """  #237 (line in Coconut source)
    return [child for element in isElement(node) for child in element.elementNodes]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeChildren)  #234 (line in Coconut source)


def nodeContent(node: Node) -> T.List[Content]:  #241 (line in Coconut source)
    """
    nodeContent :: Node -> [Content]
    """  #244 (line in Coconut source)
    return [content for element in isElement(node) for content in elementContent(element)]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeContent)  #241 (line in Coconut source)


def nodeText(node: Node) -> T.List[str]:  #248 (line in Coconut source)
    """
    nodeText :: Node -> [Text]
    """  #251 (line in Coconut source)
    return [text for element in isElement(node) for text in elementText(element)]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeText)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def hasAttribute(name: _coconut.typing.Union[Name, str], element: Element) -> T.List[Element]:  #255 (line in Coconut source)
    """
    hasAttribute :: Name -> Element -> [Element]
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(hasAttributeText)(name, const(True), element)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttribute)  #255 (line in Coconut source)


def hasAttributeText(name: _coconut.typing.Union[Name, str], pred: _coconut.typing.Callable[[str], bool], element: Element) -> T.List[Element]:  #262 (line in Coconut source)
    """
    hasAttributeText :: Name -> (Text -> Bool) -> Element -> [Element]
    """  #265 (line in Coconut source)
    return [element,] if maybe(False, pred, attributeText(name, element)) else []  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttributeText)  #262 (line in Coconut source)


def attributeContent(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[_coconut.typing.Sequence[Content]]:  #269 (line in Coconut source)
    """
    attributeContent :: Name -> Element -> Maybe [Content]
    """  #272 (line in Coconut source)
    return _coconut_iter_getitem((_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [Just(value) for key, value in element.elementAttributes if key == name], lambda: [nothing,])))), 0)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeContent)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def attributeText(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[str]:  #276 (line in Coconut source)
    """
    attributeText :: Name -> Element -> Maybe Text
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_flat, attributeContent(name, element))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeText)  #276 (line in Coconut source)


if TYPE_CHECKING:  #283 (line in Coconut source)
    def _content_text(content: Content) -> T.List[str]:  #283 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #283 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(content: Content) -> None:  #283 (line in Coconut source)
        if _coconut.isinstance(content, ContentText) or _coconut.isinstance(content, ContentEntity):  #283 (line in Coconut source)
            pass  #283 (line in Coconut source)
        else:  #283 (line in Coconut source)
            _coconut.match_must_be_total(content)  #283 (line in Coconut source)

else:  #283 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'Content', "return": 'T.List[str]'})  #283 (line in Coconut source)
    def _content_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #283 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #283 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
        if not _coconut_match_check_1:  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #285 (line in Coconut source)
                text = _coconut_sentinel  #285 (line in Coconut source)
            if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ContentText):  #285 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is ContentText and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, ContentText, 'ContentText', 1)  #285 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #285 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[0]  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_1 = True  #285 (line in Coconut source)
            if _coconut_match_check_1:  #285 (line in Coconut source)
                text = _coconut_match_set_name_text  #285 (line in Coconut source)

                return [text,]  #285 (line in Coconut source)

        if not _coconut_match_check_1:  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #286 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #286 (line in Coconut source)
                name = _coconut_sentinel  #286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ContentEntity):  #286 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is ContentEntity and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, ContentEntity, 'ContentEntity', 1)  #286 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #286 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)
                name = _coconut_match_set_name_name  #286 (line in Coconut source)

                return ["&", name, ";"]  #286 (line in Coconut source)



        if _coconut_match_check_1 is False:  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content_text:', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)




def _flat(contents: _coconut.typing.Iterable[Content]) -> str:  #289 (line in Coconut source)
    """Contents as text, where an entity is as it's written."""  #290 (line in Coconut source)
    return "".join((piece for content in contents for piece in _content_text(content)))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #289 (line in Coconut source)


__all__ = [  #294 (line in Coconut source)
    "Name",  #295 (line in Coconut source)
    "toName",  #296 (line in Coconut source)
    "Content",  #297 (line in Coconut source)
    "Instruction",  #298 (line in Coconut source)
    "Miscellaneous",  #299 (line in Coconut source)
    "ExternalID",  #300 (line in Coconut source)
    "Doctype",  #301 (line in Coconut source)
    "Prologue",  #302 (line in Coconut source)
    "Element",  #303 (line in Coconut source)
    "Node",  #304 (line in Coconut source)
    "Document",  #305 (line in Coconut source)
    "Event",  #306 (line in Coconut source)
    "isElement",  #307 (line in Coconut source)
    "isInstruction",  #308 (line in Coconut source)
    "isContent",  #309 (line in Coconut source)
    "isComment",  #310 (line in Coconut source)
    "isNamed",  #311 (line in Coconut source)
    "elementChildren",  #312 (line in Coconut source)
    "elementContent",  #313 (line in Coconut source)
    "elementText",  #314 (line in Coconut source)
    "nodeChildren",  #315 (line in Coconut source)
    "nodeContent",  #316 (line in Coconut source)
    "nodeText",  #317 (line in Coconut source)
    "hasAttribute",  #318 (line in Coconut source)
    "hasAttributeText",  #319 (line in Coconut source)
    "attributeContent",  #320 (line in Coconut source)
    "attributeText",  #321 (line in Coconut source)
    "Attributes",  #322 (line in Coconut source)
    "ContentText",  #323 (line in Coconut source)
    "ContentEntity",  #324 (line in Coconut source)
    "MiscInstruction",  #325 (line in Coconut source)
    "MiscComment",  #326 (line in Coconut source)
    "SystemID",  #327 (line in Coconut source)
    "PublicID",  #328 (line in Coconut source)
    "NodeElement",  #329 (line in Coconut source)
    "NodeInstruction",  #330 (line in Coconut source)
    "NodeContent",  #331 (line in Coconut source)
    "NodeComment",  #332 (line in Coconut source)
    "EventBeginDocument",  #333 (line in Coconut source)
    "EventEndDocument",  #334 (line in Coconut source)
    "EventBeginDoctype",  #335 (line in Coconut source)
    "EventEndDoctype",  #336 (line in Coconut source)
    "EventInstruction",  #337 (line in Coconut source)
    "EventBeginElement",  #338 (line in Coconut source)
    "EventEndElement",  #339 (line in Coconut source)
    "EventContent",  #340 (line in Coconut source)
    "EventComment",  #341 (line in Coconut source)
    "EventCDATA"]  #342 (line in Coconut source)
