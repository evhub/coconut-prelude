#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13548ae1

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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

        if _coconut.isinstance(name, Name):  #53 (line in Coconut source)
            _coconut_case_name_0 = name  #53 (line in Coconut source)
            return _coconut_case_name_0  #53 (line in Coconut source)
        if not name.startswith("{"):  #54 (line in Coconut source)
            return Name(name)  #54 (line in Coconut source)
        namespace, brace, local = name[1:].partition("}")  #56 (line in Coconut source)
        if not brace:  #57 (line in Coconut source)
            raise ValueError(f"Invalid Clark notation: {name!r}")  #58 (line in Coconut source)
        return Name(local, Just(namespace))  #59 (line in Coconut source)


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

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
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




@deriving(Ord, Read)  #62 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Content'))  #63 (line in Coconut source)
class _coconut_union_Content(_coconut.union_base):  #63 (line in Coconut source)
    """
    data Content = ContentText Text | ContentEntity Text
    -- text, or the name of an entity that it's not known what it stands for
    """  #67 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentText], _coconut.typing.Type[ContentEntity]], ...]]'  #63 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        _coconut_union_variants = ('ContentText', 'ContentEntity')  #63 (line in Coconut source)
class ContentText(_coconut_union_Content, _coconut.typing.NamedTuple("ContentText", [("text", 'str')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('text',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        text: str  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #68 (line in Coconut source)
class ContentEntity(_coconut_union_Content, _coconut.typing.NamedTuple("ContentEntity", [("name", 'str')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('name',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        name: str  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #69 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    Content = ContentText | ContentEntity  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentText, ContentEntity)  #63 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #63 (line in Coconut source)
    Content = _coconut_union_Content  #63 (line in Coconut source)

@deriving(Ord, Read)  #72 (line in Coconut source)
class Instruction(_coconut.typing.NamedTuple("Instruction", [("instructionTarget", 'str'), ("instructionData", 'str')])):  #73 (line in Coconut source)
    """
    data Instruction = Instruction {instructionTarget :: Text, instructionData :: Text}
    -- <?target data?>
    """  #77 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('instructionTarget', 'instructionData')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        instructionTarget: str  #73 (line in Coconut source)
        instructionData: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instructionTarget, instructionData,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instructionTarget', 'instructionData'))  #73 (line in Coconut source)

@deriving(Ord, Read)  #80 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Miscellaneous'))  #81 (line in Coconut source)
class _coconut_union_Miscellaneous(_coconut.union_base):  #81 (line in Coconut source)
    """
    data Miscellaneous = MiscInstruction Instruction | MiscComment Text
    -- what can be outside of the root element
    """  #85 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MiscInstruction], _coconut.typing.Type[MiscComment]], ...]]'  #81 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Miscellaneous]]'  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        _coconut_union_variants = ('MiscInstruction', 'MiscComment')  #81 (line in Coconut source)
class MiscInstruction(_coconut_union_Miscellaneous, _coconut.typing.NamedTuple("MiscInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('instruction',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        instruction: Instruction  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #86 (line in Coconut source)
class MiscComment(_coconut_union_Miscellaneous, _coconut.typing.NamedTuple("MiscComment", [("comment", 'str')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('comment',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        comment: str  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #87 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    Miscellaneous = MiscInstruction | MiscComment  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Miscellaneous.__union_variants__ = (MiscInstruction, MiscComment)  #81 (line in Coconut source)
    _coconut_union_Miscellaneous.__union__ = _coconut_union_Miscellaneous  #81 (line in Coconut source)
    Miscellaneous = _coconut_union_Miscellaneous  #81 (line in Coconut source)

@deriving(Ord, Read)  #90 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ExternalID'))  #91 (line in Coconut source)
class _coconut_union_ExternalID(_coconut.union_base):  #91 (line in Coconut source)
    """
    data ExternalID = SystemID Text | PublicID Text Text
    """  #94 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    if TYPE_CHECKING:  #91 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SystemID], _coconut.typing.Type[PublicID]], ...]]'  #91 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExternalID]]'  #91 (line in Coconut source)
    else:  #91 (line in Coconut source)
        _coconut_union_variants = ('SystemID', 'PublicID')  #91 (line in Coconut source)
class SystemID(_coconut_union_ExternalID, _coconut.typing.NamedTuple("SystemID", [("uri", 'str')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('uri',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        uri: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #95 (line in Coconut source)
class PublicID(_coconut_union_ExternalID, _coconut.typing.NamedTuple("PublicID", [("public", 'str'), ("uri", 'str')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('public', 'uri')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        public: str  #96 (line in Coconut source)
        uri: str  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (public, uri,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('public', 'uri'))  #96 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    ExternalID = SystemID | PublicID  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    _coconut_union_ExternalID.__union_variants__ = (SystemID, PublicID)  #91 (line in Coconut source)
    _coconut_union_ExternalID.__union__ = _coconut_union_ExternalID  #91 (line in Coconut source)
    ExternalID = _coconut_union_ExternalID  #91 (line in Coconut source)

@deriving(Ord, Read)  #99 (line in Coconut source)
class Doctype(_coconut.typing.NamedTuple("Doctype", [("doctypeName", 'str'), ("doctypeID", 'Maybe[ExternalID]')])):  #100 (line in Coconut source)
    """
    data Doctype = Doctype {doctypeName :: Text, doctypeID :: Maybe ExternalID}
    """  #103 (line in Coconut source)


    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('doctypeName', 'doctypeID')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        doctypeName: str  #100 (line in Coconut source)
        doctypeID: Maybe[ExternalID]  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (doctypeName, doctypeID,) = _coconut.data_field_getters(2)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    def __new__(cls, doctypeName: str, doctypeID: Maybe[ExternalID]=nothing):  #100 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (doctypeName, doctypeID))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #100 (line in Coconut source)
        _field_defaults = {"doctypeID": __new__.__defaults__[0]}  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('doctypeName', 'doctypeID'))  #100 (line in Coconut source)

@deriving(Ord, Read)  #106 (line in Coconut source)
class Prologue(_coconut.typing.NamedTuple("Prologue", [("prologueBefore", '_coconut.typing.Sequence[Miscellaneous]'), ("prologueDoctype", 'Maybe[Doctype]'), ("prologueAfter", '_coconut.typing.Sequence[Miscellaneous]')])):  #107 (line in Coconut source)
    """
    data Prologue = Prologue {prologueBefore :: [Miscellaneous], prologueDoctype :: Maybe Doctype, prologueAfter :: [Miscellaneous]}
    """  #114 (line in Coconut source)


#: an element's attributes, in order
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('prologueBefore', 'prologueDoctype', 'prologueAfter')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        prologueBefore: _coconut.typing.Sequence[Miscellaneous]  #107 (line in Coconut source)
        prologueDoctype: Maybe[Doctype]  #107 (line in Coconut source)
        prologueAfter: _coconut.typing.Sequence[Miscellaneous]  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prologueBefore, prologueDoctype, prologueAfter,) = _coconut.data_field_getters(3)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    def __new__(cls,  #107 (line in Coconut source)
        prologueBefore: _coconut.typing.Sequence[Miscellaneous]=(),  #108 (line in Coconut source)
        prologueDoctype: Maybe[Doctype]=nothing,  #109 (line in Coconut source)
        prologueAfter: _coconut.typing.Sequence[Miscellaneous]=()):  #110 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prologueBefore, prologueDoctype, prologueAfter))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #107 (line in Coconut source)
        _field_defaults = {"prologueBefore": __new__.__defaults__[0], "prologueDoctype": __new__.__defaults__[1], "prologueAfter": __new__.__defaults__[2]}  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prologueBefore', 'prologueDoctype', 'prologueAfter'))  #107 (line in Coconut source)

if TYPE_CHECKING:  #118 (line in Coconut source)
    Attributes = _coconut.TypeAliasType("Attributes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])]')  # type: _coconut.typing.TypeAlias  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    Attributes = _coconut_type_alias('Attributes', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])]', _coconut.globals())  #118 (line in Coconut source)



@deriving(Ord, Read)  #121 (line in Coconut source)
class Element(_coconut.typing.NamedTuple("Element", [("elementName", 'Name'), ("elementAttributes", 'Attributes'), ("elementNodes", '_coconut.typing.Sequence[Node]')])):  #122 (line in Coconut source)
    """
    data Element = Element {elementName :: Name, elementAttributes :: [(Name, [Content])], elementNodes :: [Node]}
    """  #125 (line in Coconut source)


    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('elementName', 'elementAttributes', 'elementNodes')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        elementName: Name  #122 (line in Coconut source)
        elementAttributes: Attributes  #122 (line in Coconut source)
        elementNodes: _coconut.typing.Sequence[Node]  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elementName, elementAttributes, elementNodes,) = _coconut.data_field_getters(3)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    def __new__(cls, elementName: Name, elementAttributes: Attributes=(), elementNodes: _coconut.typing.Sequence[Node]=()):  #122 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (elementName, elementAttributes, elementNodes))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #122 (line in Coconut source)
        _field_defaults = {"elementAttributes": __new__.__defaults__[0], "elementNodes": __new__.__defaults__[1]}  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elementName', 'elementAttributes', 'elementNodes'))  #122 (line in Coconut source)

@deriving(Ord, Read)  #128 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Node'))  #129 (line in Coconut source)
class _coconut_union_Node(_coconut.union_base):  #129 (line in Coconut source)
    """
    data Node = NodeElement Element | NodeInstruction Instruction | NodeContent Content | NodeComment Text
    """  #132 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NodeElement], _coconut.typing.Type[NodeInstruction], _coconut.typing.Type[NodeContent], _coconut.typing.Type[NodeComment]], ...]]'  #129 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #129 (line in Coconut source)
    else:  #129 (line in Coconut source)
        _coconut_union_variants = ('NodeElement', 'NodeInstruction', 'NodeContent', 'NodeComment')  #129 (line in Coconut source)
class NodeElement(_coconut_union_Node, _coconut.typing.NamedTuple("NodeElement", [("element", 'Element')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('element',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        element: Element  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #133 (line in Coconut source)
class NodeInstruction(_coconut_union_Node, _coconut.typing.NamedTuple("NodeInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('instruction',)  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        instruction: Instruction  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #134 (line in Coconut source)
class NodeContent(_coconut_union_Node, _coconut.typing.NamedTuple("NodeContent", [("content", 'Content')]), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('content',)  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        content: Content  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #135 (line in Coconut source)
class NodeComment(_coconut_union_Node, _coconut.typing.NamedTuple("NodeComment", [("comment", 'str')]), _coconut.union_variant):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('comment',)  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        comment: str  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #136 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    Node = NodeElement | NodeInstruction | NodeContent | NodeComment  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (NodeElement, NodeInstruction, NodeContent, NodeComment)  #129 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #129 (line in Coconut source)
    Node = _coconut_union_Node  #129 (line in Coconut source)

@deriving(Ord, Read)  #139 (line in Coconut source)
class Document(_coconut.typing.NamedTuple("Document", [("documentPrologue", 'Prologue'), ("documentRoot", 'Element'), ("documentEpilogue", '_coconut.typing.Sequence[Miscellaneous]')])):  #140 (line in Coconut source)
    """
    data Document = Document {documentPrologue :: Prologue, documentRoot :: Element, documentEpilogue :: [Miscellaneous]}
    """  #143 (line in Coconut source)


    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('documentPrologue', 'documentRoot', 'documentEpilogue')  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        documentPrologue: Prologue  #140 (line in Coconut source)
        documentRoot: Element  #140 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (documentPrologue, documentRoot, documentEpilogue,) = _coconut.data_field_getters(3)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    def __new__(cls, documentPrologue: Prologue, documentRoot: Element, documentEpilogue: _coconut.typing.Sequence[Miscellaneous]=()):  #140 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (documentPrologue, documentRoot, documentEpilogue))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #140 (line in Coconut source)
        _field_defaults = {"documentEpilogue": __new__.__defaults__[0]}  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('documentPrologue', 'documentRoot', 'documentEpilogue'))  #140 (line in Coconut source)

class _coconut_union_Event(_coconut.union_base):  #146 (line in Coconut source)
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
    """  #160 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EventBeginDocument], _coconut.typing.Type[EventEndDocument], _coconut.typing.Type[EventBeginDoctype], _coconut.typing.Type[EventEndDoctype], _coconut.typing.Type[EventInstruction], _coconut.typing.Type[EventBeginElement], _coconut.typing.Type[EventEndElement], _coconut.typing.Type[EventContent], _coconut.typing.Type[EventComment], _coconut.typing.Type[EventCDATA]], ...]]'  #146 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Event]]'  #146 (line in Coconut source)
    else:  #146 (line in Coconut source)
        _coconut_union_variants = ('EventBeginDocument', 'EventEndDocument', 'EventBeginDoctype', 'EventEndDoctype', 'EventInstruction', 'EventBeginElement', 'EventEndElement', 'EventContent', 'EventComment', 'EventCDATA')  #146 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Event'))(_coconut_union_Event)  #146 (line in Coconut source)
class EventBeginDocument(_coconut_union_Event, _coconut.collections.namedtuple("EventBeginDocument", ()), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ()  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)

class EventEndDocument(_coconut_union_Event, _coconut.collections.namedtuple("EventEndDocument", ()), _coconut.union_variant):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ()  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)

class EventBeginDoctype(_coconut_union_Event, _coconut.typing.NamedTuple("EventBeginDoctype", [("name", 'str'), ("external", 'Maybe[ExternalID]')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('name', 'external')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        name: str  #163 (line in Coconut source)
        external: Maybe[ExternalID]  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, external,) = _coconut.data_field_getters(2)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'external'))  #163 (line in Coconut source)
class EventEndDoctype(_coconut_union_Event, _coconut.collections.namedtuple("EventEndDoctype", ()), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ()  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)

class EventInstruction(_coconut_union_Event, _coconut.typing.NamedTuple("EventInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('instruction',)  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        instruction: Instruction  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #165 (line in Coconut source)
class EventBeginElement(_coconut_union_Event, _coconut.typing.NamedTuple("EventBeginElement", [("name", 'Name'), ("attributes", 'Attributes')]), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('name', 'attributes')  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        name: Name  #166 (line in Coconut source)
        attributes: Attributes  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes,) = _coconut.data_field_getters(2)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes'))  #166 (line in Coconut source)
class EventEndElement(_coconut_union_Event, _coconut.typing.NamedTuple("EventEndElement", [("name", 'Name')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('name',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        name: Name  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #167 (line in Coconut source)
class EventContent(_coconut_union_Event, _coconut.typing.NamedTuple("EventContent", [("content", 'Content')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('content',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        content: Content  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #168 (line in Coconut source)
class EventComment(_coconut_union_Event, _coconut.typing.NamedTuple("EventComment", [("comment", 'str')]), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('comment',)  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        comment: str  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #169 (line in Coconut source)
class EventCDATA(_coconut_union_Event, _coconut.typing.NamedTuple("EventCDATA", [("text", 'str')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('text',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        text: str  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #170 (line in Coconut source)


# Finding things in them. Each gives a list, so that they go together with (>=>):


if TYPE_CHECKING:  #146 (line in Coconut source)
    Event = EventBeginDocument | EventEndDocument | EventBeginDoctype | EventEndDoctype | EventInstruction | EventBeginElement | EventEndElement | EventContent | EventComment | EventCDATA  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    _coconut_union_Event.__union_variants__ = (EventBeginDocument, EventEndDocument, EventBeginDoctype, EventEndDoctype, EventInstruction, EventBeginElement, EventEndElement, EventContent, EventComment, EventCDATA)  #146 (line in Coconut source)
    _coconut_union_Event.__union__ = _coconut_union_Event  #146 (line in Coconut source)
    Event = _coconut_union_Event  #146 (line in Coconut source)

def isElement(node: Node) -> T.List[Element]:  #176 (line in Coconut source)
    """
    isElement :: Node -> [Element]
    """  #179 (line in Coconut source)
    return [node.element,] if (isinstance)(node, NodeElement) else []  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isElement)  #176 (line in Coconut source)


def isInstruction(node: Node) -> T.List[Instruction]:  #183 (line in Coconut source)
    """
    isInstruction :: Node -> [Instruction]
    """  #186 (line in Coconut source)
    return [node.instruction,] if (isinstance)(node, NodeInstruction) else []  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInstruction)  #183 (line in Coconut source)


def isContent(node: Node) -> T.List[Content]:  #190 (line in Coconut source)
    """
    isContent :: Node -> [Content]
    """  #193 (line in Coconut source)
    return [node.content,] if (isinstance)(node, NodeContent) else []  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isContent)  #190 (line in Coconut source)


def isComment(node: Node) -> T.List[str]:  #197 (line in Coconut source)
    """
    isComment :: Node -> [Text]
    """  #200 (line in Coconut source)
    return [node.comment,] if (isinstance)(node, NodeComment) else []  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isComment)  #197 (line in Coconut source)


def isNamed(name: _coconut.typing.Union[Name, str], element: Element) -> T.List[Element]:  #204 (line in Coconut source)
    """
    isNamed :: Name -> Element -> [Element]
    """  #207 (line in Coconut source)
    return [element,] if element.elementName == name else []  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNamed)  #204 (line in Coconut source)


def elementChildren(element: Element) -> T.List[Element]:  #211 (line in Coconut source)
    """
    elementChildren :: Element -> [Element]
    """  #214 (line in Coconut source)
    return [child for node in element.elementNodes for child in isElement(node)]  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementChildren)  #211 (line in Coconut source)


def elementContent(element: Element) -> T.List[Content]:  #218 (line in Coconut source)
    """
    elementContent :: Element -> [Content]
    """  #221 (line in Coconut source)
    return [content for node in element.elementNodes for content in isContent(node)]  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementContent)  #218 (line in Coconut source)


def elementText(element: Element) -> T.List[str]:  #225 (line in Coconut source)
    """
    elementText :: Element -> [Text]
    """  #228 (line in Coconut source)
    return [text for content in elementContent(element) for text in _content_text(content)]  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementText)  #225 (line in Coconut source)


def nodeChildren(node: Node) -> T.List[Node]:  #232 (line in Coconut source)
    """
    nodeChildren :: Node -> [Node]
    """  #235 (line in Coconut source)
    return [child for element in isElement(node) for child in element.elementNodes]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeChildren)  #232 (line in Coconut source)


def nodeContent(node: Node) -> T.List[Content]:  #239 (line in Coconut source)
    """
    nodeContent :: Node -> [Content]
    """  #242 (line in Coconut source)
    return [content for element in isElement(node) for content in elementContent(element)]  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeContent)  #239 (line in Coconut source)


def nodeText(node: Node) -> T.List[str]:  #246 (line in Coconut source)
    """
    nodeText :: Node -> [Text]
    """  #249 (line in Coconut source)
    return [text for element in isElement(node) for text in elementText(element)]  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeText)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def hasAttribute(name: _coconut.typing.Union[Name, str], element: Element) -> T.List[Element]:  #253 (line in Coconut source)
    """
    hasAttribute :: Name -> Element -> [Element]
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(hasAttributeText)(name, const(True), element)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttribute)  #253 (line in Coconut source)


def hasAttributeText(name: _coconut.typing.Union[Name, str], pred: _coconut.typing.Callable[[str], bool], element: Element) -> T.List[Element]:  #260 (line in Coconut source)
    """
    hasAttributeText :: Name -> (Text -> Bool) -> Element -> [Element]
    """  #263 (line in Coconut source)
    return [element,] if maybe(False, pred, attributeText(name, element)) else []  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttributeText)  #260 (line in Coconut source)


def attributeContent(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[_coconut.typing.Sequence[Content]]:  #267 (line in Coconut source)
    """
    attributeContent :: Name -> Element -> Maybe [Content]
    """  #270 (line in Coconut source)
    return _coconut_iter_getitem((_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [Just(value) for key, value in element.elementAttributes if key == name], lambda: [nothing,])))), 0)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeContent)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def attributeText(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[str]:  #274 (line in Coconut source)
    """
    attributeText :: Name -> Element -> Maybe Text
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_flat, attributeContent(name, element))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeText)  #274 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    def _content_text(content: Content) -> T.List[str]:  #281 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #281 (line in Coconut source)
            if _coconut.isinstance(content, ContentText) or _coconut.isinstance(content, ContentEntity):  #281 (line in Coconut source)
                pass  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                _coconut.match_must_be_total(content)  #281 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #283 (line in Coconut source)
            text = content.text  #283 (line in Coconut source)
            return [text,]  #283 (line in Coconut source)
        if _coconut.isinstance(content, ContentEntity):  #284 (line in Coconut source)
            name = content.name  #284 (line in Coconut source)
            return ["&", name, ";"]  #284 (line in Coconut source)


        raise _coconut.NotImplementedError  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'Content', "return": 'T.List[str]'})  #281 (line in Coconut source)
    def _content_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_1:  #283 (line in Coconut source)
            if _coconut_match_args_len == 1:  #283 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ContentText):  #283 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, ContentText, 'ContentText', 1)  #283 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #283 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[0]  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)
                text = _coconut_match_set_name_text  #283 (line in Coconut source)

                return [text,]  #283 (line in Coconut source)

        if not _coconut_match_check_1:  #284 (line in Coconut source)
            if _coconut_match_args_len == 1:  #284 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ContentEntity):  #284 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, ContentEntity, 'ContentEntity', 1)  #284 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #284 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_1 = True  #284 (line in Coconut source)
            if _coconut_match_check_1:  #284 (line in Coconut source)
                name = _coconut_match_set_name_name  #284 (line in Coconut source)

                return ["&", name, ";"]  #284 (line in Coconut source)



        if _coconut_match_check_1 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content_text:', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)




def _flat(contents: _coconut.typing.Iterable[Content]) -> str:  #287 (line in Coconut source)
    """Contents as text, where an entity is as it's written."""  #288 (line in Coconut source)
    return "".join((piece for content in contents for piece in _content_text(content)))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #287 (line in Coconut source)


__all__ = [  #292 (line in Coconut source)
    "Name",  #293 (line in Coconut source)
    "toName",  #294 (line in Coconut source)
    "Content",  #295 (line in Coconut source)
    "Instruction",  #296 (line in Coconut source)
    "Miscellaneous",  #297 (line in Coconut source)
    "ExternalID",  #298 (line in Coconut source)
    "Doctype",  #299 (line in Coconut source)
    "Prologue",  #300 (line in Coconut source)
    "Element",  #301 (line in Coconut source)
    "Node",  #302 (line in Coconut source)
    "Document",  #303 (line in Coconut source)
    "Event",  #304 (line in Coconut source)
    "isElement",  #305 (line in Coconut source)
    "isInstruction",  #306 (line in Coconut source)
    "isContent",  #307 (line in Coconut source)
    "isComment",  #308 (line in Coconut source)
    "isNamed",  #309 (line in Coconut source)
    "elementChildren",  #310 (line in Coconut source)
    "elementContent",  #311 (line in Coconut source)
    "elementText",  #312 (line in Coconut source)
    "nodeChildren",  #313 (line in Coconut source)
    "nodeContent",  #314 (line in Coconut source)
    "nodeText",  #315 (line in Coconut source)
    "hasAttribute",  #316 (line in Coconut source)
    "hasAttributeText",  #317 (line in Coconut source)
    "attributeContent",  #318 (line in Coconut source)
    "attributeText",  #319 (line in Coconut source)
    "Attributes",  #320 (line in Coconut source)
    "ContentText",  #321 (line in Coconut source)
    "ContentEntity",  #322 (line in Coconut source)
    "MiscInstruction",  #323 (line in Coconut source)
    "MiscComment",  #324 (line in Coconut source)
    "SystemID",  #325 (line in Coconut source)
    "PublicID",  #326 (line in Coconut source)
    "NodeElement",  #327 (line in Coconut source)
    "NodeInstruction",  #328 (line in Coconut source)
    "NodeContent",  #329 (line in Coconut source)
    "NodeComment",  #330 (line in Coconut source)
    "EventBeginDocument",  #331 (line in Coconut source)
    "EventEndDocument",  #332 (line in Coconut source)
    "EventBeginDoctype",  #333 (line in Coconut source)
    "EventEndDoctype",  #334 (line in Coconut source)
    "EventInstruction",  #335 (line in Coconut source)
    "EventBeginElement",  #336 (line in Coconut source)
    "EventEndElement",  #337 (line in Coconut source)
    "EventContent",  #338 (line in Coconut source)
    "EventComment",  #339 (line in Coconut source)
    "EventCDATA"]  #340 (line in Coconut source)
