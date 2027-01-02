#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d7d678

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Morpheus/App/Internal/ResolverValue.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.App.Internal.ResolverValue: what fields are resolved to, and what
whole APIs are resolved with.

Anything that a field can have is also written as a plain Python value: None,
text, numbers, bools, lists, and dicts from fields to their resolvers, which
`asResolverValue` understands.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from collections import abc  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Aeson import Array  #14 (line in Coconut source)
from prelude.Data.Aeson import Bool  #14 (line in Coconut source)
from prelude.Data.Aeson import Number  #14 (line in Coconut source)
from prelude.Data.Aeson import Object  #14 (line in Coconut source)
from prelude.Data.Aeson import String  #14 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #14 (line in Coconut source)
import prelude.Data.Aeson as _A  #15 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import ResolverState  #16 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import asResolver  #16 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import asks  #16 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import isResolver  #16 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ScalarValue  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import decodeScientific  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import replaceValue  #19 (line in Coconut source)
import prelude.Data.Morpheus.Internal.AST as _AST  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import internal  #25 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #26 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #26 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #26 (line in Coconut source)


#: type ResolverEntry m = (FieldName, m (ResolverValue m))
#: -- or the value itself, if nothing has to be done for it
if TYPE_CHECKING:  #31 (line in Coconut source)
    ResolverEntry = _coconut.TypeAliasType("ResolverEntry", '(_coconut.typing.Tuple[str, T.Any])')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    ResolverEntry = _coconut_type_alias('ResolverEntry', '(_coconut.typing.Tuple[str, T.Any])', _coconut.globals())  #31 (line in Coconut source)


#: newtype ObjectTypeResolver m = ObjectTypeResolver
#:   {objectFields :: HashMap FieldName (m (ResolverValue m))}
if TYPE_CHECKING:  #35 (line in Coconut source)
    ObjectTypeResolver = _coconut.TypeAliasType("ObjectTypeResolver", 'T.Mapping[str, T.Any]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    ObjectTypeResolver = _coconut_type_alias('ObjectTypeResolver', 'T.Mapping[str, T.Any]', _coconut.globals())  #35 (line in Coconut source)



class NamedResolverRef(_coconut.NamedTuple("NamedResolverRef", [("resolverTypeName", 'str'), ("resolverArgument", '_coconut.typing.Sequence[_AST.Value]')])):  #38 (line in Coconut source)
    """
    data NamedResolverRef = NamedResolverRef
      {resolverTypeName :: TypeName, resolverArgument :: [ValidValue]}
    """  #42 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('resolverTypeName', 'resolverArgument')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        resolverTypeName: str  #38 (line in Coconut source)
        resolverArgument: _coconut.typing.Sequence[_AST.Value]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resolverTypeName, resolverArgument,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resolverTypeName', 'resolverArgument'))  #38 (line in Coconut source)

class _coconut_union_ResolverValue(_coconut.union_base):  #45 (line in Coconut source)
    """
    data ResolverValue m
      = ResNull
      | ResScalar ScalarValue
      | ResList [ResolverValue m]
      | ResEnum TypeName
      | ResObject (Maybe TypeName) (ObjectTypeResolver m)
      | ResRef (m NamedResolverRef)
      | ResLazy (m (ResolverValue m))
    """  #55 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ResNull], _coconut.typing.Type[ResScalar], _coconut.typing.Type[ResList], _coconut.typing.Type[ResEnum], _coconut.typing.Type[ResObject], _coconut.typing.Type[ResRef], _coconut.typing.Type[ResLazy]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ResolverValue]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('ResNull', 'ResScalar', 'ResList', 'ResEnum', 'ResObject', 'ResRef', 'ResLazy')  #45 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ResolverValue = _coconut.class_named(_coconut_py_str('ResolverValue'))(_coconut_union_ResolverValue)  #45 (line in Coconut source)
class ResNull(_coconut_union_ResolverValue, _coconut.collections.namedtuple("ResNull", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class ResScalar(_coconut_union_ResolverValue, _coconut.NamedTuple("ResScalar", [("value", 'ScalarValue')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('value',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        value: ScalarValue  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #57 (line in Coconut source)
class ResList(_coconut_union_ResolverValue, _coconut.NamedTuple("ResList", [("items", '_coconut.typing.Sequence[T.Any]')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('items',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        items: _coconut.typing.Sequence[T.Any]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #58 (line in Coconut source)
class ResEnum(_coconut_union_ResolverValue, _coconut.NamedTuple("ResEnum", [("name", 'str')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('name',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        name: str  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #59 (line in Coconut source)
class ResObject(_coconut_union_ResolverValue, _coconut.NamedTuple("ResObject", [("typename", 'Maybe[str]'), ("fields", 'ObjectTypeResolver')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('typename', 'fields')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        typename: Maybe[str]  #60 (line in Coconut source)
        fields: ObjectTypeResolver  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typename, fields,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typename', 'fields'))  #60 (line in Coconut source)
class ResRef(_coconut_union_ResolverValue, _coconut.NamedTuple("ResRef", [("ref", 'T.Any')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('ref',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        ref: T.Any  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #61 (line in Coconut source)
class ResLazy(_coconut_union_ResolverValue, _coconut.NamedTuple("ResLazy", [("action", 'T.Any')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('action',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        action: T.Any  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #62 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    ResolverValue: _coconut.typing.TypeAlias = ResNull | ResScalar | ResList | ResEnum | ResObject | ResRef | ResLazy  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_ResolverValue.__union_variants__ = (ResNull, ResScalar, ResList, ResEnum, ResObject, ResRef, ResLazy)  #45 (line in Coconut source)
    _coconut_union_ResolverValue.__union__ = _coconut_union_ResolverValue  #45 (line in Coconut source)
    ResolverValue = _coconut_union_ResolverValue  #45 (line in Coconut source)

if TYPE_CHECKING:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def asResolverValue(x: T.Any) -> ResolverValue:  #65 (line in Coconut source)
        """What a plain Python value stands for."""  #65 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_x_0 = x  #68 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_0, ResolverValue):  #68 (line in Coconut source)
            return _coconut_case_x_0  #68 (line in Coconut source)
        if x is None:  #69 (line in Coconut source)
            return ResNull()  #69 (line in Coconut source)
        _coconut_case_x_1 = x  #70 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_1, (bool, int, float, str)):  #70 (line in Coconut source)
            return ResScalar(_coconut_case_x_1)  #70 (line in Coconut source)
        _coconut_case_x_2 = x  #71 (line in Coconut source)
        if isResolver(_coconut_case_x_2):  #71 (line in Coconut source)
            return ResLazy(_coconut_case_x_2)  #71 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #72 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, abc.Mapping):  #72 (line in Coconut source)
            return mkObjectMaybe(nothing, _coconut_case_x_3.items())  #72 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #73 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #73 (line in Coconut source)
            return asResolverValue(_coconut_case_x_4)  #73 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #74 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #74 (line in Coconut source)
            return ResNull()  #74 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #75 (line in Coconut source)
        if (isinstance)(_coconut_case_x_5, _AST.Value):  #75 (line in Coconut source)
            return _constant(_coconut_case_x_5)  #75 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #76 (line in Coconut source)
        if (isinstance)(_coconut_case_x_6, abc.Iterable):  #76 (line in Coconut source)
            return ResList(list(_coconut_case_x_6))  #76 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #77 (line in Coconut source)
        return ResLazy(asResolver(_coconut_case_x_7))  #77 (line in Coconut source)


else:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'ResolverValue'})  #65 (line in Coconut source)
    def asResolverValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
        """What a plain Python value stands for."""  #65 (line in Coconut source)
        while True:  #65 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #65 (line in Coconut source)
            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    x = _coconut_match_set_name_x  #68 (line in Coconut source)
                    if (_coconut.isinstance)(x, ResolverValue):  #68 (line in Coconut source)

                        return x  #68 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        _coconut_match_check_0 = False  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
                if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)

                    return ResNull()  #69 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)
                    if (_coconut.isinstance)(x, (bool, int, float, str)):  #70 (line in Coconut source)

                        return ResScalar(x)  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        _coconut_match_check_0 = False  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)
                    if isResolver(x):  #71 (line in Coconut source)

                        return ResLazy(x)  #71 (line in Coconut source)
                    else:  #71 (line in Coconut source)
                        _coconut_match_check_0 = False  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)
                    if (isinstance)(x, abc.Mapping):  #72 (line in Coconut source)

                        return _coconut_tail_call_of(mkObjectMaybe)(nothing, x.items())  #72 (line in Coconut source)
                    else:  #72 (line in Coconut source)
                        _coconut_match_check_0 = False  #72 (line in Coconut source)

            if not _coconut_match_check_0:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #73 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #73 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_0 = True  #73 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #73 (line in Coconut source)
                            _coconut_match_check_0 = None  #73 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)

                    try:  #73 (line in Coconut source)
                        _coconut_tre_check_0 = asResolverValue is _coconut_recursive_func_0  #73 (line in Coconut source)
                    except _coconut.NameError:  #73 (line in Coconut source)
                        _coconut_tre_check_0 = False  #73 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #73 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #73 (line in Coconut source)
                        continue  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        return _coconut_tail_call_of(asResolverValue)(x)  #73 (line in Coconut source)


            if not _coconut_match_check_0:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #74 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_0 = True  #74 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #74 (line in Coconut source)
                            _coconut_match_check_0 = None  #74 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)

                    return ResNull()  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)
                    if (isinstance)(x, _AST.Value):  #75 (line in Coconut source)

                        return _coconut_tail_call_of(_constant)(x)  #75 (line in Coconut source)
                    else:  #75 (line in Coconut source)
                        _coconut_match_check_0 = False  #75 (line in Coconut source)

            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #76 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    x = _coconut_match_set_name_x  #76 (line in Coconut source)
                    if (isinstance)(x, abc.Iterable):  #76 (line in Coconut source)

                        return ResList(list(x))  #76 (line in Coconut source)
                    else:  #76 (line in Coconut source)
                        _coconut_match_check_0 = False  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)

                    return ResLazy(asResolver(x))  #77 (line in Coconut source)



            if not _coconut_match_check_0:  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def asResolverValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #65 (line in Coconut source)
            return None  #65 (line in Coconut source)

    _coconut_recursive_func_0 = asResolverValue  #65 (line in Coconut source)



if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _constant(x: _AST.Value) -> ResolverValue:  #80 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, _AST.Null, '_AST.Null', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _AST.Scalar, '_AST.Scalar', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _AST.Enum, '_AST.Enum', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _AST.List, '_AST.List', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _AST.Object, '_AST.Object', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_AST.Null, _coconut.typing.cast(_AST.Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #82 (line in Coconut source)
            return ResNull()  #82 (line in Coconut source)
        if _coconut.isinstance(x, _AST.Scalar):  #83 (line in Coconut source)
            _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(_AST.Scalar)(x))[0]  #83 (line in Coconut source)
            return ResScalar(_coconut_case_x_8)  #83 (line in Coconut source)
        if _coconut.isinstance(x, _AST.Enum):  #84 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(_AST.Enum)(x))[0]  #84 (line in Coconut source)
            return ResEnum(name)  #84 (line in Coconut source)
        if _coconut.isinstance(x, _AST.List):  #85 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(_AST.List)(x))[0]  #85 (line in Coconut source)
            return ResList(list(xs))  #85 (line in Coconut source)
        if _coconut.isinstance(x, _AST.Object):  #86 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(_AST.Object)(x))[0]  #86 (line in Coconut source)
            return mkObjectMaybe(nothing, fields.items())  #86 (line in Coconut source)
        return error(f"{x!r} isn't a value")  #87 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_AST.Value', "return": 'ResolverValue'})  #80 (line in Coconut source)
    def _constant(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_11, _AST.Null):  #82 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, _AST.Null, '_AST.Null', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #82 (line in Coconut source)
                        _coconut_match_check_1 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, _AST.Null, '_AST.Null', 0, ())  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)

                return ResNull()  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_13, _AST.Scalar):  #83 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _AST.Scalar, '_AST.Scalar', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #83 (line in Coconut source)
                        _coconut_match_check_1 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, _AST.Scalar, '_AST.Scalar', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return ResScalar(x)  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_15, _AST.Enum):  #84 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _AST.Enum, '_AST.Enum', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_16[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #84 (line in Coconut source)
                        _coconut_match_check_1 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, _AST.Enum, '_AST.Enum', 1, ())  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                name = _coconut_match_set_name_name  #84 (line in Coconut source)

                return ResEnum(name)  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_17, _AST.List):  #85 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, _AST.List, '_AST.List', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_18[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_1 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #85 (line in Coconut source)
                        _coconut_match_check_1 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, _AST.List, '_AST.List', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #85 (line in Coconut source)

                return ResList(list(xs))  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_19, _AST.Object):  #86 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, _AST.Object, '_AST.Object', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_20[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #86 (line in Coconut source)
                        _coconut_match_check_1 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, _AST.Object, '_AST.Object', 1, ())  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #86 (line in Coconut source)

                return _coconut_tail_call_of(mkObjectMaybe)(nothing, fields.items())  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"{x!r} isn't a value")  #87 (line in Coconut source)



        if not _coconut_match_check_1:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constant', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #80 (line in Coconut source)




if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def mkArgument(x: T.Any) -> _AST.Value:  #90 (line in Coconut source)
        """
    What a resolver is given for a plain Python value: the GraphQL value that it is.
    """  #90 (line in Coconut source)

        _coconut_case_x_9 = x  #95 (line in Coconut source)
        if (isinstance)(_coconut_case_x_9, _AST.Value):  #95 (line in Coconut source)
            return _coconut_case_x_9  #95 (line in Coconut source)
        return replaceValue(toJSON(x))  #96 (line in Coconut source)


else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_AST.Value'})  #90 (line in Coconut source)
    def mkArgument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """
    What a resolver is given for a plain Python value: the GraphQL value that it is.
    """  #90 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #90 (line in Coconut source)
        if not _coconut_match_check_2:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_2 = True  #95 (line in Coconut source)
            if _coconut_match_check_2:  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)
                if (isinstance)(x, _AST.Value):  #95 (line in Coconut source)

                    return x  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_2 = False  #95 (line in Coconut source)

        if not _coconut_match_check_2:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_2 = True  #96 (line in Coconut source)
            if _coconut_match_check_2:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)

                return _coconut_tail_call_of(replaceValue)(toJSON(x))  #96 (line in Coconut source)



        if _coconut_match_check_2 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mkArgument', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




def mkString(text: str) -> ResolverValue:  #99 (line in Coconut source)
    """
    mkString :: Text -> ResolverValue m
    """  #102 (line in Coconut source)
    return ResScalar(text)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkString)  #99 (line in Coconut source)


def mkFloat(x: float) -> ResolverValue:  #106 (line in Coconut source)
    """
    mkFloat :: Double -> ResolverValue m
    """  #109 (line in Coconut source)
    return ResScalar(float(x))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFloat)  #106 (line in Coconut source)


def mkInt(n: int) -> ResolverValue:  #113 (line in Coconut source)
    """
    mkInt :: Int -> ResolverValue m
    """  #116 (line in Coconut source)
    return ResScalar(n)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkInt)  #113 (line in Coconut source)


def mkBoolean(b: bool) -> ResolverValue:  #120 (line in Coconut source)
    """
    mkBoolean :: Bool -> ResolverValue m
    """  #123 (line in Coconut source)
    return ResScalar(b)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkBoolean)  #120 (line in Coconut source)


def mkList(xs: _coconut.typing.Iterable[T.Any]) -> ResolverValue:  #127 (line in Coconut source)
    """
    mkList :: [ResolverValue m] -> ResolverValue m
    """  #130 (line in Coconut source)
    return ResList(list(xs))  #131 (line in Coconut source)


#: mkNull :: ResolverValue m
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkList)  #127 (line in Coconut source)


mkNull: ResolverValue = ResNull()  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)


def mkEnum(name: str) -> ResolverValue:  #138 (line in Coconut source)
    """
    mkEnum :: TypeName -> ResolverValue m
    """  #141 (line in Coconut source)
    return ResEnum(name)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEnum)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def mkObject(name: str, fields: _coconut.typing.Iterable[ResolverEntry]) -> ResolverValue:  #145 (line in Coconut source)
    """
    mkObject :: TypeName -> [ResolverEntry m] -> ResolverValue m
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(mkObjectMaybe)(Just(name), fields)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkObject)  #145 (line in Coconut source)


def mkObjectMaybe(name: Maybe[str], fields: _coconut.typing.Iterable[ResolverEntry]) -> ResolverValue:  #152 (line in Coconut source)
    """
    mkObjectMaybe :: Maybe TypeName -> [ResolverEntry m] -> ResolverValue m
    -- without its type's name, it's of the type that its field has
    """  #156 (line in Coconut source)
    return ResObject(name, frozendict(fields))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkObjectMaybe)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def mkUnion(name: str, fields: _coconut.typing.Iterable[ResolverEntry]) -> ResolverValue:  #160 (line in Coconut source)
    """
    mkUnion :: TypeName -> [ResolverEntry m] -> ResolverValue m
    -- an object of one of the union's types
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(mkObject)(name, fields)  #165 (line in Coconut source)


# From JSON:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnion)  #160 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def mkValue(v: _A.Value) -> ResolverValue:  #171 (line in Coconut source)
        """
    mkValue :: Value -> f (ResolverValue m)
    -- what JSON says: an object's type is its "__typename", and the text
    --  "@SELF::ARG.name" is the argument that the field was given
    """  #171 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #178 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Object)(v))[0]  #178 (line in Coconut source)
            return mkObjectMaybe(  #178 (line in Coconut source)
                _name(fields.get("__typename")), [(k, mkValue(x)) for k, x in fields.items()])  #179 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #181 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Array)(v))[0]  #181 (line in Coconut source)
            return ResList(list(map(mkValue, items)))  #181 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #182 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Number)(v))[0]  #182 (line in Coconut source)
            return ResScalar(decodeScientific(n))  #182 (line in Coconut source)
        if _coconut.isinstance(v, Bool):  #183 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Bool)(v))[0]  #183 (line in Coconut source)
            return ResScalar(b)  #183 (line in Coconut source)
        if _coconut.isinstance(v, String) and _coconut.bool():  #184 (line in Coconut source)
            name = _coconut_sentinel  #184 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(String)(v))[0]  #184 (line in Coconut source)
            if "." not in name:  #184 (line in Coconut source)
                return ResLazy(  #184 (line in Coconut source)
                    asks(((lambda _coconut_obj: _coconut_obj.currentSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("currentSelection"))).__fmap__(  #185 (line in Coconut source)
                        lambda sel: (  #186 (line in Coconut source)
                            mkValue(toJSON(sel.selectionArguments[name].argumentValue))  #187 (line in Coconut source)
                            if name in sel.selectionArguments  #188 (line in Coconut source)
                            else ResNull())))  #189 (line in Coconut source)
        if _coconut.isinstance(v, String):  #193 (line in Coconut source)
            text = _coconut_sentinel  #193 (line in Coconut source)
            return ResScalar(text)  #193 (line in Coconut source)
        return ResNull()  #194 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": '_A.Value', "return": 'ResolverValue'})  #171 (line in Coconut source)
    def mkValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """
    mkValue :: Value -> f (ResolverValue m)
    -- what JSON says: an object's type is its "__typename", and the text
    --  "@SELF::ARG.name" is the argument that the field was given
    """  #171 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_sentinel  #171 (line in Coconut source)
        if not _coconut_match_check_3:  #178 (line in Coconut source)
            if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #178 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Object, 'Object', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_26[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_3 = True  #178 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #178 (line in Coconut source)
                        _coconut_match_check_3 = None  #178 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_25, Object, 'Object', 1, ())  #178 (line in Coconut source)
            if _coconut_match_check_3:  #178 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #178 (line in Coconut source)

                return _coconut_tail_call_of(mkObjectMaybe)(  #178 (line in Coconut source)
                    _name(fields.get("__typename")), [(k, mkValue(x)) for k, x in fields.items()])  #179 (line in Coconut source)

        if not _coconut_match_check_3:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #181 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Array, 'Array', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_28[0]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_3 = True  #181 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #181 (line in Coconut source)
                        _coconut_match_check_3 = None  #181 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_27, Array, 'Array', 1, ())  #181 (line in Coconut source)
            if _coconut_match_check_3:  #181 (line in Coconut source)
                items = _coconut_match_set_name_items  #181 (line in Coconut source)

                return ResList(list(map(mkValue, items)))  #181 (line in Coconut source)

        if not _coconut_match_check_3:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #182 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Number, 'Number', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #182 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_30[0]  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_3 = True  #182 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #182 (line in Coconut source)
                        _coconut_match_check_3 = None  #182 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_29, Number, 'Number', 1, ())  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                n = _coconut_match_set_name_n  #182 (line in Coconut source)

                return ResScalar(decodeScientific(n))  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #183 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #183 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_32[0]  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_3 = True  #183 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #183 (line in Coconut source)
                        _coconut_match_check_3 = None  #183 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_31, Bool, 'Bool', 1, ())  #183 (line in Coconut source)
            if _coconut_match_check_3:  #183 (line in Coconut source)
                b = _coconut_match_set_name_b  #183 (line in Coconut source)

                return ResScalar(b)  #183 (line in Coconut source)

        if not _coconut_match_check_3:  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #184 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_33, String, 'String', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #184 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_24[0]  #184 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_34, _coconut.str)) and (_coconut.len(_coconut_match_temp_34) >= 11) and (_coconut_match_temp_34.startswith("@SELF::ARG.")):  #184 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_temp_34[11:]  #184 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_35  #184 (line in Coconut source)
                            if not _coconut_match_kwargs:  #184 (line in Coconut source)
                                _coconut_match_check_3 = True  #184 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #184 (line in Coconut source)
                        _coconut_match_check_3 = None  #184 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_33, String, 'String', 1, ())  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)
                name = _coconut_match_set_name_name  #184 (line in Coconut source)
                if "." not in name:  #184 (line in Coconut source)

                    return ResLazy(  #184 (line in Coconut source)
                        asks(((lambda _coconut_obj: _coconut_obj.currentSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("currentSelection"))).__fmap__(  #185 (line in Coconut source)
                            lambda sel: (  #186 (line in Coconut source)
                                mkValue(toJSON(sel.selectionArguments[name].argumentValue))  #187 (line in Coconut source)
                                if name in sel.selectionArguments  #188 (line in Coconut source)
                                else ResNull())))  #189 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_3 = False  #184 (line in Coconut source)

        if not _coconut_match_check_3:  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #193 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_24 is _coconut_match_temp_36 or _coconut.isinstance(_coconut_match_temp_36, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String))):  #193 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, String, 'String', 1) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_match_temp_36 else _coconut_match_temp_36  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_37[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_3 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #193 (line in Coconut source)
                        _coconut_match_check_3 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_36, String, 'String', 1, ())  #193 (line in Coconut source)
            if _coconut_match_check_3:  #193 (line in Coconut source)
                text = _coconut_match_set_name_text  #193 (line in Coconut source)

                return ResScalar(text)  #193 (line in Coconut source)

        if not _coconut_match_check_3:  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_3 = True  #194 (line in Coconut source)
            if _coconut_match_check_3:  #194 (line in Coconut source)

                return ResNull()  #194 (line in Coconut source)



        if not _coconut_match_check_3:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mkValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #171 (line in Coconut source)




if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _name(v: _coconut.typing.Optional[_A.Value]) -> Maybe[str]:  #197 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if _coconut.isinstance(v, String):  #199 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(v))[0]  #199 (line in Coconut source)
            return Just(text)  #199 (line in Coconut source)
        return nothing  #200 (line in Coconut source)


else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": '_coconut.typing.Optional[_A.Value]', "return": 'Maybe[str]'})  #197 (line in Coconut source)
    def _name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not _coconut_match_check_4:  #199 (line in Coconut source)
            if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #199 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, String, 'String', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_39[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_4 = True  #199 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #199 (line in Coconut source)
                        _coconut_match_check_4 = None  #199 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_38, String, 'String', 1, ())  #199 (line in Coconut source)
            if _coconut_match_check_4:  #199 (line in Coconut source)
                text = _coconut_match_set_name_text  #199 (line in Coconut source)

                return _coconut_tail_call_of(Just)(text)  #199 (line in Coconut source)

        if not _coconut_match_check_4:  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_4 = True  #200 (line in Coconut source)
            if _coconut_match_check_4:  #200 (line in Coconut source)

                return nothing  #200 (line in Coconut source)



        if not _coconut_match_check_4:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #197 (line in Coconut source)




@_coconut_tco  #203 (line in Coconut source)
def lookupResJSON(name: str, v: _A.Value) -> GQLResult[ObjectTypeResolver]:  #203 (line in Coconut source)
    """
    lookupResJSON :: FieldName -> Value -> f (ObjectTypeResolver m)
    """  #206 (line in Coconut source)
    _coconut_case_match_to_0 = v  #207 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        _coconut_match_set_name_fields = _coconut.unmatched  #208 (line in Coconut source)
        fields = _coconut.unmatched  #208 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #208 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_0, Object, 'Object', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #208 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_40[0]  #208 (line in Coconut source)
            _coconut_case_match_check_0 = True  #208 (line in Coconut source)
    if _coconut_case_match_check_0:  #208 (line in Coconut source)
        fields = _coconut_match_set_name_fields  #208 (line in Coconut source)
    if _coconut_case_match_check_0 and not (name in fields):  #208 (line in Coconut source)
        _coconut_case_match_check_0 = False  #208 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            assert name in fields  #208 (line in Coconut source)
        return _coconut_tail_call_of(requireObject)(mkValue(fields[name]))  #208 (line in Coconut source)
    return _coconut_tail_call_of(Success)(frozendict())  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupResJSON)  #203 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def requireObject(x: T.Any) -> GQLResult[ObjectTypeResolver]:  #212 (line in Coconut source)
    """
    requireObject :: MonadError GQLError f => ResolverValue m -> f (ObjectTypeResolver m)
    """  #215 (line in Coconut source)
    _coconut_case_match_to_1 = asResolverValue(x)  #216 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #217 (line in Coconut source)
    if TYPE_CHECKING:  #217 (line in Coconut source)
        _coconut_match_set_name_fields = _coconut.unmatched  #217 (line in Coconut source)
        fields = _coconut.unmatched  #217 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, ResObject):  #217 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ResObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, ResObject, 'ResObject', 2)  #217 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #217 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_41[1]  #217 (line in Coconut source)
            _coconut_case_match_check_1 = True  #217 (line in Coconut source)
    if _coconut_case_match_check_1:  #217 (line in Coconut source)
        fields = _coconut_match_set_name_fields  #217 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #217 (line in Coconut source)
        return _coconut_tail_call_of(Success)(fields)  #217 (line in Coconut source)
    return _coconut_tail_call_of(failed)(internal("resolver must be an object"))  #218 (line in Coconut source)


# Named resolvers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireObject)  #212 (line in Coconut source)


class NamedResolver(_coconut.NamedTuple("NamedResolver", [("resolverName", 'str'), ("resolverFun", '_coconut.typing.Callable[[_coconut.typing.Sequence[_AST.Value]], T.Any]')])):  #224 (line in Coconut source)
    """
    data NamedResolver m = NamedResolver
      {resolverName :: TypeName, resolverFun :: [ValidValue] -> m [NamedResolverResult m]}
    -- the objects of a type, for what identifies each of them
    """  #229 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('resolverName', 'resolverFun')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        resolverName: str  #224 (line in Coconut source)
        resolverFun: _coconut.typing.Callable[[_coconut.typing.Sequence[_AST.Value]], T.Any]  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resolverName, resolverFun,) = _coconut.data_field_getters(2)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)

    def __repr__(self) -> str:  #230 (line in Coconut source)
        return f'NamedResolver {{ name = "{self.resolverName}" }}'  #230 (line in Coconut source)


    #: type ResolverMap m = HashMap TypeName (NamedResolver m)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resolverName', 'resolverFun'))  #230 (line in Coconut source)

if TYPE_CHECKING:  #234 (line in Coconut source)
    ResolverMap = _coconut.TypeAliasType("ResolverMap", 'T.Mapping[str, NamedResolver]')  # type: _coconut.typing.TypeAlias  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    ResolverMap = _coconut_type_alias('ResolverMap', 'T.Mapping[str, NamedResolver]', _coconut.globals())  #234 (line in Coconut source)



class _coconut_union_NamedResolverResult(_coconut.union_base):  #237 (line in Coconut source)
    """
    data NamedResolverResult m
      = NamedObjectResolver (ObjectTypeResolver m)
      | NamedUnionResolver NamedResolverRef
      | NamedEnumResolver TypeName
      | NamedScalarResolver ScalarValue
      | NamedNullResolver
    """  #245 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    if TYPE_CHECKING:  #237 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NamedObjectResolver], _coconut.typing.Type[NamedUnionResolver], _coconut.typing.Type[NamedEnumResolver], _coconut.typing.Type[NamedScalarResolver], _coconut.typing.Type[NamedNullResolver]], ...]]'  #237 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NamedResolverResult]]'  #237 (line in Coconut source)
    else:  #237 (line in Coconut source)
        _coconut_union_variants = ('NamedObjectResolver', 'NamedUnionResolver', 'NamedEnumResolver', 'NamedScalarResolver', 'NamedNullResolver')  #237 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NamedResolverResult = _coconut.class_named(_coconut_py_str('NamedResolverResult'))(_coconut_union_NamedResolverResult)  #237 (line in Coconut source)
class NamedObjectResolver(_coconut_union_NamedResolverResult, _coconut.NamedTuple("NamedObjectResolver", [("fields", 'ObjectTypeResolver')]), _coconut.union_variant):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('fields',)  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        fields: ObjectTypeResolver  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fields,) = _coconut.data_field_getters(1)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fields',))  #246 (line in Coconut source)
class NamedUnionResolver(_coconut_union_NamedResolverResult, _coconut.NamedTuple("NamedUnionResolver", [("ref", 'NamedResolverRef')]), _coconut.union_variant):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('ref',)  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        ref: NamedResolverRef  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #247 (line in Coconut source)
class NamedEnumResolver(_coconut_union_NamedResolverResult, _coconut.NamedTuple("NamedEnumResolver", [("name", 'str')]), _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('name',)  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        name: str  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #248 (line in Coconut source)
class NamedScalarResolver(_coconut_union_NamedResolverResult, _coconut.NamedTuple("NamedScalarResolver", [("value", 'ScalarValue')]), _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('value',)  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        value: ScalarValue  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #249 (line in Coconut source)
class NamedNullResolver(_coconut_union_NamedResolverResult, _coconut.collections.namedtuple("NamedNullResolver", ()), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ()  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)



# A whole API:


#: type of an operation's fields: the fields, or a ResolverState that finds them
if TYPE_CHECKING:  #237 (line in Coconut source)
    NamedResolverResult: _coconut.typing.TypeAlias = NamedObjectResolver | NamedUnionResolver | NamedEnumResolver | NamedScalarResolver | NamedNullResolver  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    _coconut_union_NamedResolverResult.__union_variants__ = (NamedObjectResolver, NamedUnionResolver, NamedEnumResolver, NamedScalarResolver, NamedNullResolver)  #237 (line in Coconut source)
    _coconut_union_NamedResolverResult.__union__ = _coconut_union_NamedResolverResult  #237 (line in Coconut source)
    NamedResolverResult = _coconut_union_NamedResolverResult  #237 (line in Coconut source)

if TYPE_CHECKING:  #257 (line in Coconut source)
    Root = _coconut.TypeAliasType("Root", '_coconut.typing.Union[ObjectTypeResolver, ResolverState[ObjectTypeResolver]]')  # type: _coconut.typing.TypeAlias  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    Root = _coconut_type_alias('Root', '_coconut.typing.Union[ObjectTypeResolver, ResolverState[ObjectTypeResolver]]', _coconut.globals())  #257 (line in Coconut source)



class _coconut_union_RootResolverValue(_coconut.union_base):  #260 (line in Coconut source)
    """
    data RootResolverValue e m
      = RootResolverValue
          { queryResolver        :: ResolverState (ObjectTypeResolver (Resolver QUERY e m)),
            mutationResolver     :: ResolverState (ObjectTypeResolver (Resolver MUTATION e m)),
            subscriptionResolver :: ResolverState (ObjectTypeResolver (Resolver SUBSCRIPTION e m)),
            channelMap           :: Maybe (Selection VALID -> ResolverState (Channel e)) }
      | NamedResolversValue {queryResolverMap :: ResolverMap (Resolver QUERY e m)}
    -- the first is an OperationResolvers here
    """  #270 (line in Coconut source)

    __slots__ = ()  #260 (line in Coconut source)
    if TYPE_CHECKING:  #260 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OperationResolvers], _coconut.typing.Type[NamedResolversValue]], ...]]'  #260 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RootResolverValue]]'  #260 (line in Coconut source)
    else:  #260 (line in Coconut source)
        _coconut_union_variants = ('OperationResolvers', 'NamedResolversValue')  #260 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RootResolverValue = _coconut.class_named(_coconut_py_str('RootResolverValue'))(_coconut_union_RootResolverValue)  #260 (line in Coconut source)
class OperationResolvers(_coconut_union_RootResolverValue, _coconut.NamedTuple("OperationResolvers", [("queryResolver", 'Root'), ("mutationResolver", 'Root'), ("subscriptionResolver", 'Root'), ("channelMap", 'Maybe[_coconut.typing.Callable[[_AST.Selection], ResolverState[T.Any]]]')]), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ('queryResolver', 'mutationResolver', 'subscriptionResolver', 'channelMap')  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        queryResolver: Root  #272 (line in Coconut source)
        mutationResolver: Root  #272 (line in Coconut source)
        subscriptionResolver: Root  #272 (line in Coconut source)
        channelMap: Maybe[_coconut.typing.Callable[[_AST.Selection], ResolverState[T.Any]]]  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queryResolver, mutationResolver, subscriptionResolver, channelMap,) = _coconut.data_field_getters(4)  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)
    def __new__(cls,  #272 (line in Coconut source)
        queryResolver: Root=frozendict(),  #273 (line in Coconut source)
        mutationResolver: Root=frozendict(),  #274 (line in Coconut source)
        subscriptionResolver: Root=frozendict(),  #275 (line in Coconut source)
        channelMap: Maybe[_coconut.typing.Callable[[_AST.Selection], ResolverState[T.Any]]]=nothing):  #276 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (queryResolver, mutationResolver, subscriptionResolver, channelMap))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #272 (line in Coconut source)
        _field_defaults = {"queryResolver": __new__.__defaults__[0], "mutationResolver": __new__.__defaults__[1], "subscriptionResolver": __new__.__defaults__[2], "channelMap": __new__.__defaults__[3]}  #272 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queryResolver', 'mutationResolver', 'subscriptionResolver', 'channelMap'))  #272 (line in Coconut source)

class NamedResolversValue(_coconut_union_RootResolverValue, _coconut.NamedTuple("NamedResolversValue", [("queryResolverMap", 'ResolverMap')]), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('queryResolverMap',)  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        queryResolverMap: ResolverMap  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queryResolverMap,) = _coconut.data_field_getters(1)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queryResolverMap',))  #279 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    RootResolverValue: _coconut.typing.TypeAlias = OperationResolvers | NamedResolversValue  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    _coconut_union_RootResolverValue.__union_variants__ = (OperationResolvers, NamedResolversValue)  #260 (line in Coconut source)
    _coconut_union_RootResolverValue.__union__ = _coconut_union_RootResolverValue  #260 (line in Coconut source)
    RootResolverValue = _coconut_union_RootResolverValue  #260 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def jsonResolvers(v: T.Any) -> GQLResult[RootResolverValue]:  #282 (line in Coconut source)
    """
    parseJSON :: Value -> Parser (RootResolverValue e m)
    -- an API that always gives the same answers, which are in an object with
    --  a "query", a "mutation", and a "subscription"
    """  #287 (line in Coconut source)
    _coconut_where_value_0 = toJSON(v)  #295 (line in Coconut source)


    return _coconut_tail_call_of(lookupResJSON("query", _coconut_where_value_0).__bind__)(  #288 (line in Coconut source)
        lambda query: lookupResJSON("mutation", _coconut_where_value_0).__bind__(  #289 (line in Coconut source)
            lambda mutation: lookupResJSON("subscription", _coconut_where_value_0).__fmap__(  #290 (line in Coconut source)
                _coconut_partial(OperationResolvers, query, mutation))))  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonResolvers)  #282 (line in Coconut source)


__all__ = [  #298 (line in Coconut source)
    "asResolverValue",  #299 (line in Coconut source)
    "jsonResolvers",  #300 (line in Coconut source)
    "lookupResJSON",  #301 (line in Coconut source)
    "mkArgument",  #302 (line in Coconut source)
    "mkBoolean",  #303 (line in Coconut source)
    "mkEnum",  #304 (line in Coconut source)
    "mkFloat",  #305 (line in Coconut source)
    "mkInt",  #306 (line in Coconut source)
    "mkList",  #307 (line in Coconut source)
    "mkNull",  #308 (line in Coconut source)
    "mkObject",  #309 (line in Coconut source)
    "mkObjectMaybe",  #310 (line in Coconut source)
    "mkString",  #311 (line in Coconut source)
    "mkUnion",  #312 (line in Coconut source)
    "mkValue",  #313 (line in Coconut source)
    "NamedEnumResolver",  #314 (line in Coconut source)
    "NamedObjectResolver",  #315 (line in Coconut source)
    "NamedResolver",  #316 (line in Coconut source)
    "NamedResolverRef",  #317 (line in Coconut source)
    "NamedResolverResult",  #318 (line in Coconut source)
    "NamedResolversValue",  #319 (line in Coconut source)
    "NamedScalarResolver",  #320 (line in Coconut source)
    "NamedUnionResolver",  #321 (line in Coconut source)
    "ObjectTypeResolver",  #322 (line in Coconut source)
    "OperationResolvers",  #323 (line in Coconut source)
    "requireObject",  #324 (line in Coconut source)
    "ResEnum",  #325 (line in Coconut source)
    "ResLazy",  #326 (line in Coconut source)
    "ResList",  #327 (line in Coconut source)
    "ResObject",  #328 (line in Coconut source)
    "ResolverEntry",  #329 (line in Coconut source)
    "ResolverMap",  #330 (line in Coconut source)
    "ResolverValue",  #331 (line in Coconut source)
    "ResRef",  #332 (line in Coconut source)
    "ResScalar",  #333 (line in Coconut source)
    "Root",  #334 (line in Coconut source)
    "RootResolverValue"]  #335 (line in Coconut source)
