#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x29e1f66

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Hakyll/Web/Template/Context.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Template.Context (the hakyll package): what the names in a template
stand for.

    postContext = dateField("date", "%B %e, %Y") <> defaultContext

The first of the Contexts that are put together that has a field is the one
that it's from.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



import datetime as _datetime  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

from prelude.base.classes import asTypeOf  #14 (line in Coconut source)
from prelude.base.classes import fail  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #17 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #18 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #18 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeM  #18 (line in Coconut source)
from prelude.Data.Time.Format import TimeLocale  #18 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import getRoute  #24 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import loadBody  #24 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import loadSnapshot  #24 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import noResult  #24 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerAsk  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Snapshot  #25 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #31 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #31 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import toFilePath  #31 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #32 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import getMetadata  #33 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import lookupString  #33 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import Metadata  #33 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceModificationTime  #34 (line in Coconut source)
from prelude.Hakyll.Core.Util.String import needlePrefix  #35 (line in Coconut source)
from prelude.Hakyll.Core.Util.String import splitAll  #35 (line in Coconut source)
from prelude.Hakyll.Web.Html import toUrl  #36 (line in Coconut source)
from prelude.System.FilePath import dropExtension  #37 (line in Coconut source)
from prelude.System.FilePath import splitDirectories  #37 (line in Coconut source)
from prelude.System.FilePath import takeBaseName  #37 (line in Coconut source)


class _coconut_union_ContextField(_coconut.union_base):  #40 (line in Coconut source)
    """
    data ContextField = EmptyField | StringField String | forall a. ListField (Context a) [Item a]
    -- EmptyField is a boolean one that's true
    """  #44 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EmptyField], _coconut.typing.Type[StringField], _coconut.typing.Type[ListField]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ContextField]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('EmptyField', 'StringField', 'ListField')  #40 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ContextField'))(_coconut_union_ContextField)  #40 (line in Coconut source)
class EmptyField(_coconut_union_ContextField, _coconut.collections.namedtuple("EmptyField", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class StringField(_coconut_union_ContextField, _coconut.typing.NamedTuple("StringField", [("text", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('text',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        text: str  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #46 (line in Coconut source)
class ListField(_coconut_union_ContextField, _coconut.typing.NamedTuple("ListField", [("context", 'T.Any'), ("items", '_coconut.typing.Sequence[Item[T.Any]]')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('context', 'items')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        context: T.Any  #47 (line in Coconut source)
        items: _coconut.typing.Sequence[Item[T.Any]]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (context, items,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('context', 'items'))  #47 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    ContextField = EmptyField | StringField | ListField  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_ContextField.__union_variants__ = (EmptyField, StringField, ListField)  #40 (line in Coconut source)
    _coconut_union_ContextField.__union__ = _coconut_union_ContextField  #40 (line in Coconut source)
    ContextField = _coconut_union_ContextField  #40 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_Context(_coconut.typing.Tuple['_coconut.typing.Callable[[str, _coconut.typing.Sequence[str], Item[_coconut_typevar_A_0]], Compiler[ContextField]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __match_args__ = ('unContext',)  #50 (line in Coconut source)
        def __new__(cls, unContext: '_coconut.typing.Callable[[str, _coconut.typing.Sequence[str], Item[_coconut_typevar_A_0]], Compiler[ContextField]]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def unContext(self) -> '_coconut.typing.Callable[[str, _coconut.typing.Sequence[str], Item[_coconut_typevar_A_0]], Compiler[ContextField]]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_Context(_coconut.typing.NamedTuple("Context", [("unContext", '_coconut.typing.Callable[[str, _coconut.typing.Sequence[str], Item[_coconut_typevar_A_0]], Compiler[ContextField]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class Context(_coconut_data_fields_Context[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
    """
    newtype Context a = Context {unContext :: String -> [String] -> Item a -> Compiler ContextField}
    -- from a name, and its arguments, and an item that it's a field of
    """  #54 (line in Coconut source)

    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('unContext',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        unContext: _coconut.typing.Callable[[str, _coconut.typing.Sequence[str], Item[_coconut_typevar_A_0]], Compiler[ContextField]]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unContext,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    def __mappend__(self, other: Context[_coconut_typevar_A_0]) -> Context[_coconut_typevar_A_0]:  #56 (line in Coconut source)
        return Context(  #56 (line in Coconut source)
            lambda key, args, item: asCompiler(self.unContext(key, args, item)).__alt__(  #57 (line in Coconut source)
                other.unContext(key, args, item)))  #58 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __mempty__() -> Context[T.Any]:  #63 (line in Coconut source)
        return missingField  #63 (line in Coconut source)


    def __contramap__(  #65 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_0]) -> Context[_coconut_typevar_B_0]:  #66 (line in Coconut source)
        return Context(  #65 (line in Coconut source)
            lambda key, args, item: self.unContext(key, args, item.__fmap__(func)))  #66 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    def __conquer__() -> Context[T.Any]:  #70 (line in Coconut source)
        return missingField  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __divide__(self, func: _coconut.typing.Callable[[_coconut_typevar_C_0], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_B_1])], other: Context[_coconut_typevar_B_1]) -> Context[_coconut_typevar_C_0]:  #72 (line in Coconut source)
        def _coconut_lambda_0(x: _coconut_typevar_C_0):  #73 (line in Coconut source)
            return func(x)[0]  #73 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut_typevar_C_0": lambda: _coconut_typevar_C_0})  #73 (line in Coconut source)



        def _coconut_lambda_1(x: _coconut_typevar_C_0):  #76 (line in Coconut source)
            return func(x)[1]  #76 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"_coconut_typevar_C_0": lambda: _coconut_typevar_C_0})  #73 (line in Coconut source)



        return _coconut_tail_call_of(self.__contramap__(_coconut_lambda_0).__mappend__)(  #73 (line in Coconut source)
            other.__contramap__(_coconut_lambda_1))  #74 (line in Coconut source)


    def __choose__(  #77 (line in Coconut source)
            self,  #79 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_C_1], Either[_coconut_typevar_A_0, _coconut_typevar_B_2]],  #78 (line in Coconut source)
            other:  #80 (line in Coconut source)
        Context[_coconut_typevar_B_2]) -> Context[_coconut_typevar_C_1]:  #77 (line in Coconut source)
        return Context(  #77 (line in Coconut source)
            lambda key, args, item: (either)(  #78 (line in Coconut source)
                lambda body: self.unContext(key, args, Item(item.itemIdentifier, body)),  #79 (line in Coconut source)
                lambda body: other.unContext(key, args, Item(item.itemIdentifier, body)),  #80 (line in Coconut source)
            func(item.itemBody)))  #78 (line in Coconut source)


    def __repr__(self) -> str:  #84 (line in Coconut source)
        return "<Context>"  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unContext',))  #84 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)

def _field(key: str, value: _coconut.typing.Callable[[Item[_coconut_typevar_A_1]], Compiler[ContextField]]) -> Context[_coconut_typevar_A_1]:  #87 (line in Coconut source)
    return Context(  #87 (line in Coconut source)
        lambda name, _, item: value(item) if name == key else noResult(f"Tried field {key}"))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #87 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def field(key: str, value: _coconut.typing.Callable[[Item[_coconut_typevar_A_2]], Compiler[str]]) -> Context[_coconut_typevar_A_2]:  #92 (line in Coconut source)
    """
    field :: String -> (Item a -> Compiler String) -> Context a
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_field)(key, lambda item: asCompiler(value(item)).__fmap__(StringField))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #92 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def boolField(key: str, check: _coconut.typing.Callable[[Item[_coconut_typevar_A_3]], bool]) -> Context[_coconut_typevar_A_3]:  #99 (line in Coconut source)
    """
    boolField :: String -> (Item a -> Bool) -> Context a
    -- for $if(key)$
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(boolFieldM)(key, _coconut_base_compose(check, (Compiler.__pure__, 0, False)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boolField)  #99 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def boolFieldM(key: str, check: _coconut.typing.Callable[[Item[_coconut_typevar_A_4]], Compiler[bool]]) -> Context[_coconut_typevar_A_4]:  #107 (line in Coconut source)
    """
    boolFieldM :: String -> (Item a -> Compiler Bool) -> Context a
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(_field)(key, lambda item: asCompiler(check(item)).__bind__(  #111 (line in Coconut source)
        lambda is_true: pure(EmptyField()) if is_true else noResult(f"Field {key} is false")))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boolFieldM)  #107 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def constField(key: str, value: str) -> Context[T.Any]:  #116 (line in Coconut source)
    """
    constField :: String -> String -> Context a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(field)(key, lambda _: Compiler.__pure__(value))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constField)  #116 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def listField(  #123 (line in Coconut source)
    key: str,  #124 (line in Coconut source)
    context: Context[_coconut_typevar_A_5],  #125 (line in Coconut source)
    items: Compiler[_coconut.typing.Sequence[Item[_coconut_typevar_A_5]]]  #126 (line in Coconut source)
    ) -> Context[T.Any]:  #127 (line in Coconut source)
    """
    listField :: String -> Context a -> Compiler [Item a] -> Context b
    -- for $for(key)$, where the names inside of it are the context's
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(listFieldWith)(key, context, lambda _: items)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listField)  #123 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def listFieldWith(  #135 (line in Coconut source)
    key: str,  #136 (line in Coconut source)
    context: Context[_coconut_typevar_A_6],  #137 (line in Coconut source)
    items: _coconut.typing.Callable[[Item[_coconut_typevar_B_3]], Compiler[_coconut.typing.Sequence[Item[_coconut_typevar_A_6]]]]  #138 (line in Coconut source)
    ) -> Context[_coconut_typevar_B_3]:  #139 (line in Coconut source)
    """
    listFieldWith :: String -> Context a -> (Item b -> Compiler [Item a]) -> Context b
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_field)(key, lambda item: asCompiler(items(item)).__fmap__(_coconut_partial(ListField, context)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFieldWith)  #135 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #146 (line in Coconut source)

def functionField(name: str, func: _coconut.typing.Callable[[_coconut.typing.Sequence[str], Item[_coconut_typevar_A_7]], Compiler[str]]) -> Context[_coconut_typevar_A_7]:  #146 (line in Coconut source)
    """
    functionField :: String -> ([String] -> Item a -> Compiler String) -> Context a
    -- for $name("argument")$
    """  #150 (line in Coconut source)
    return Context(lambda key, args, item: (  #151 (line in Coconut source)
        asCompiler(func(args, item)).__fmap__(StringField) if key == name  #152 (line in Coconut source)
        else noResult(f"Tried function field {name}")))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(functionField)  #146 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def mapContext(func: _coconut.typing.Callable[[str], str], context: Context[_coconut_typevar_A_8]) -> Context[_coconut_typevar_A_8]:  #157 (line in Coconut source)
    """
    mapContext :: (String -> String) -> Context a -> Context a
    -- with each field's text changed
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(mapContextBy)(lambda _: True, func, context)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapContext)  #157 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #165 (line in Coconut source)

def mapContextBy(  #165 (line in Coconut source)
    check: _coconut.typing.Callable[[str], bool],  #166 (line in Coconut source)
    func: _coconut.typing.Callable[[str], str],  #167 (line in Coconut source)
    context: Context[_coconut_typevar_A_9]  #168 (line in Coconut source)
    ) -> Context[_coconut_typevar_A_9]:  #169 (line in Coconut source)
    """
    mapContextBy :: (String -> Bool) -> (String -> String) -> Context a -> Context a
    -- for the names that a function says yes to
    """  #173 (line in Coconut source)
    return Context(lambda key, args, item: asCompiler(context.unContext(key, args, item)).__bind__(  #174 (line in Coconut source)
        _coconut_partial(_mapped, func if check(key) else ident)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapContextBy)  #165 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def _mapped(func: _coconut.typing.Callable[[str], str], value: ContextField) -> Compiler[ContextField]:  #179 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #179 (line in Coconut source)
            if _coconut.isinstance(value, StringField) or _coconut.isinstance(value, EmptyField) or _coconut.isinstance(value, ListField):  #179 (line in Coconut source)
                pass  #179 (line in Coconut source)
            else:  #179 (line in Coconut source)
                _coconut.match_must_be_total(value)  #179 (line in Coconut source)
        if _coconut.isinstance(value, StringField):  #181 (line in Coconut source)
            text = value.text  #181 (line in Coconut source)
            return Compiler.__pure__(StringField(func(text)))  #181 (line in Coconut source)
        if _coconut.isinstance(value, EmptyField):  #182 (line in Coconut source)
            return _cannot_map("boolField")  #182 (line in Coconut source)
        if _coconut.isinstance(value, ListField):  #183 (line in Coconut source)
            return _cannot_map("ListField")  #183 (line in Coconut source)


        raise _coconut.NotImplementedError  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    @_coconut_match_params('2 func, value', {"func": '_coconut.typing.Callable[[str], str]', "value": 'ContextField', "return": 'Compiler[ContextField]'})  #180 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        if not _coconut_match_check_0:  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StringField):  #181 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is StringField and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, StringField, 'StringField', 1)  #181 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                func = _coconut_match_set_name_func  #181 (line in Coconut source)
                text = _coconut_match_set_name_text  #181 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(StringField(func(text)))  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            if _coconut_match_args_len == 2:  #182 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, EmptyField):  #182 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is EmptyField and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, EmptyField, 'EmptyField', 0)  #182 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)

                return _coconut_tail_call_of(_cannot_map)("boolField")  #182 (line in Coconut source)

        if not _coconut_match_check_0:  #183 (line in Coconut source)
            if _coconut_match_args_len == 2:  #183 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ListField):  #183 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is ListField and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, ListField, 'ListField', 2)  #183 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)

                return _coconut_tail_call_of(_cannot_map)("ListField")  #183 (line in Coconut source)



        if _coconut_match_check_0 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped:', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)




@_coconut_tco  #186 (line in Coconut source)
def _cannot_map(what: str) -> Compiler[T.Any]:  #186 (line in Coconut source)
    return _coconut_tail_call_of(Compiler.__fail__)(  #186 (line in Coconut source)
        f"Hakyll.Web.Template.Context.mapContext: can't map over a {what}!")  #187 (line in Coconut source)


#: missingField :: Context a
#: -- says that there's no field with a name
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot_map)  #186 (line in Coconut source)


missingField: Context[T.Any] = Context(  #193 (line in Coconut source)
    lambda key, _, _item: noResult(f"Missing field '{key}' in context"))  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _snippet(paths: _coconut.typing.Sequence[str]) -> Compiler[str]:  #198 (line in Coconut source)

        if _coconut.isinstance(paths, _coconut.abc.Sequence) and not _coconut.isinstance(paths, (_coconut.str, _coconut.bytes)) and _coconut.len(paths) == 1:  #200 (line in Coconut source)
            path = paths[0]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
            return loadBody(path)  #200 (line in Coconut source)
        if _coconut.isinstance(paths, _coconut.abc.Sequence) and not _coconut.isinstance(paths, (_coconut.str, _coconut.bytes)) and _coconut.len(paths) == 0:  #201 (line in Coconut source)
            return Compiler.__fail__("No argument to function 'snippet()'")  #201 (line in Coconut source)
        return Compiler.__fail__("Too many arguments to function 'snippet()'")  #202 (line in Coconut source)


#: snippetField :: Context String
#: -- $snippet("path")$ is the body of another item
else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('1 paths', {"paths": '_coconut.typing.Sequence[str]', "return": 'Compiler[str]'})  #199 (line in Coconut source)
    def _snippet(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_1:  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #200 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 1):  #200 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_6[0]  #200 (line in Coconut source)
                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                        _coconut_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                path = _coconut_match_set_name_path  #200 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #200 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _snippet:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)

                return _coconut_tail_call_of(loadBody)(path)  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #201 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 0):  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_1 = True  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #201 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _snippet:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__fail__)("No argument to function 'snippet()'")  #201 (line in Coconut source)

        if not _coconut_match_check_1:  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_match_check_1:  #202 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__fail__)("Too many arguments to function 'snippet()'")  #202 (line in Coconut source)





        if _coconut_match_check_1 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _snippet:', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)




snippetField: Context[str] = functionField("snippet", lambda paths, _: _snippet(paths))  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def bodyField(key: str) -> Context[str]:  #210 (line in Coconut source)
    """
    bodyField :: String -> Context String
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(field)(key, lambda item: Compiler.__pure__(item.itemBody))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyField)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _metadata_field(key: str, name: Identifier) -> Compiler[ContextField]:  #217 (line in Coconut source)
    return _coconut_tail_call_of(Compiler.__getMetadata__(name).__bind__)(lambda metadata: (maybe)(  #218 (line in Coconut source)
        noResult(f"No '{key}' field in metadata of item {show(name)}"),  #219 (line in Coconut source)
        _coconut_base_compose(StringField, (pure, 0, False)),  #220 (line in Coconut source)
        lookupString(key, metadata)))  #218 (line in Coconut source)


#: metadataField :: Context a
#: -- whatever is in the item's metadata
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_metadata_field)  #217 (line in Coconut source)


metadataField: Context[T.Any] = Context(  #226 (line in Coconut source)
    lambda key, _, item: _metadata_field(key, item.itemIdentifier))  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def urlField(key: str) -> Context[T.Any]:  #231 (line in Coconut source)
    """
    urlField :: String -> Context a
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(field)(key, lambda item: getRoute(item.itemIdentifier).__bind__(_coconut_partial(maybe,  #235 (line in Coconut source)
        fail(f"No route url found for item {show(item.itemIdentifier)}"), _coconut_base_compose(toUrl, (pure, 0, False)))))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlField)  #231 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def pathField(key: str) -> Context[T.Any]:  #240 (line in Coconut source)
    """
    pathField :: String -> Context a
    -- the path of the file that it's from
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(field)(key, lambda item: Compiler.__pure__(toFilePath(item.itemIdentifier)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathField)  #240 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def titleField(key: str) -> Context[T.Any]:  #248 (line in Coconut source)
    """
    titleField :: String -> Context a
    -- the name of that file, for an item without a title
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(mapContext)(takeBaseName, pathField(key))  #253 (line in Coconut source)


#: defaultContext :: Context String
#: -- $body$, what's in the metadata, $url$, $path$, and $title$
if not TYPE_CHECKING: _coconut_lazy_annotate_def(titleField)  #248 (line in Coconut source)


defaultContext: Context[str] = reduce(lambda x, y: x.__mappend__(y), [  #258 (line in Coconut source)
    bodyField("body"),  #259 (line in Coconut source)
    metadataField,  #260 (line in Coconut source)
    urlField("url"),  #261 (line in Coconut source)
    pathField("path"),  #262 (line in Coconut source)
    titleField("title")])  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def dateField(key: str, fmt: str) -> Context[T.Any]:  #267 (line in Coconut source)
    """
    dateField :: String -> String -> Context a
    -- see getItemUTC, and prelude.Data.Time.Format for the format
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(dateFieldWith)(defaultTimeLocale, key, fmt)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dateField)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def dateFieldWith(locale: TimeLocale, key: str, fmt: str) -> Context[T.Any]:  #275 (line in Coconut source)
    """
    dateFieldWith :: TimeLocale -> String -> String -> Context a
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(field)(key, lambda item: asCompiler(getItemUTC(locale, item.itemIdentifier)).__fmap__(  #279 (line in Coconut source)
        _coconut_partial(formatTime, locale, fmt)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dateFieldWith)  #275 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def getItemUTC(locale: TimeLocale, name: _coconut.typing.Union[Identifier, str]) -> T.Any:  #284 (line in Coconut source)
    """
    getItemUTC :: (MonadMetadata m, MonadFail m) => TimeLocale -> Identifier -> m UTCTime
    -- from published or date in its metadata, or from its path, such as
    --  posts/2024-05-01-title.md or 2024/05/01/title.md
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(getMetadata(name).__bind__)(lambda metadata: (maybe)(  #290 (line in Coconut source)
        fail(  #291 (line in Coconut source)
            "Hakyll.Web.Template.Context.getItemUTC: could not parse time for "  #292 (line in Coconut source)
            + show(asIdentifier(name))),  #293 (line in Coconut source)
        pure,  #295 (line in Coconut source)
        _item_time(locale, asIdentifier(name), metadata)))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getItemUTC)  #284 (line in Coconut source)


_FORMATS = [  #299 (line in Coconut source)
    "%a, %d %b %Y %H:%M:%S %Z",  #300 (line in Coconut source)
    "%a, %d %b %Y %H:%M:%S",  #301 (line in Coconut source)
    "%Y-%m-%dT%H:%M:%S%Z",  #302 (line in Coconut source)
    "%Y-%m-%dT%H:%M:%S",  #303 (line in Coconut source)
    "%Y-%m-%d %H:%M:%S%Z",  #304 (line in Coconut source)
    "%Y-%m-%d %H:%M:%S",  #305 (line in Coconut source)
    "%Y-%m-%d",  #306 (line in Coconut source)
    "%d.%m.%Y",  #307 (line in Coconut source)
    "%B %e, %Y %l:%M %p",  #308 (line in Coconut source)
    "%B %e, %Y",  #309 (line in Coconut source)
    "%b %d, %Y"]  #310 (line in Coconut source)


def _item_time(  #314 (line in Coconut source)
    locale: TimeLocale,  #315 (line in Coconut source)
    name: Identifier,  #316 (line in Coconut source)
    metadata: Metadata  #317 (line in Coconut source)
    ) -> Maybe[UTCTime]:  #318 (line in Coconut source)
    fields = [lookupString(key, metadata) for key in ("published", "date")]  #319 (line in Coconut source)
    parts = splitDirectories(dropExtension(toFilePath(name)))  #320 (line in Coconut source)
    tries = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (  #321 (line in Coconut source)
        (fmt, text.x) for text in fields if (isinstance)(text, Just) for fmt in _FORMATS),  #322 (line in Coconut source)
        lambda: (  #323 (line in Coconut source)
        ("%Y-%m-%d", "-".join(splitAll("-", part)[:3])) for part in reversed(parts)),  #324 (line in Coconut source)
        lambda: (  #325 (line in Coconut source)
        ("%Y-%m-%d", "-".join(parts[i:i + 3])) for i in reversed(range(len(parts)))))))  #326 (line in Coconut source)
    return next(filter(  #328 (line in Coconut source)
        (_coconut_complex_partial(isinstance, {1: Just}, 2, ())),  #329 (line in Coconut source)
        (_parsed(locale, fmt, text) for fmt, text in tries))  #330 (line in Coconut source)
        , Nothing())  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_time)  #314 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def _parsed(locale: TimeLocale, fmt: str, text: str) -> Maybe[UTCTime]:  #334 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(parseTimeM(UTCTime, True, locale, fmt, text), nothing)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #334 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def getItemModificationTime(name: _coconut.typing.Union[Identifier, str]) -> Compiler[_datetime.datetime]:  #338 (line in Coconut source)
    """
    getItemModificationTime :: Identifier -> Compiler UTCTime
    -- when its file was changed
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(compilerAsk.__fmap__)(lambda read: resourceModificationTime(read.compilerProvider, name))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getItemModificationTime)  #338 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def modificationTimeField(key: str, fmt: str) -> Context[T.Any]:  #346 (line in Coconut source)
    """
    modificationTimeField :: String -> String -> Context a
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(modificationTimeFieldWith)(defaultTimeLocale, key, fmt)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modificationTimeField)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def modificationTimeFieldWith(locale: TimeLocale, key: str, fmt: str) -> Context[T.Any]:  #353 (line in Coconut source)
    """
    modificationTimeFieldWith :: TimeLocale -> String -> String -> Context a
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(field)(key, lambda item: getItemModificationTime(item.itemIdentifier).__fmap__(  #357 (line in Coconut source)
        _coconut_partial(formatTime, locale, fmt)))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modificationTimeFieldWith)  #353 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def teaserField(key: str, snapshot: Snapshot) -> Context[str]:  #362 (line in Coconut source)
    """
    teaserField :: String -> Snapshot -> Context String
    -- what's before <!--more--> in a snapshot of the item
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(teaserFieldWithSeparator)("<!--more-->", key, snapshot)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(teaserField)  #362 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def teaserFieldWithSeparator(  #370 (line in Coconut source)
    separator: str,  #371 (line in Coconut source)
    key: str,  #372 (line in Coconut source)
    snapshot: Snapshot  #373 (line in Coconut source)
    ) -> Context[str]:  #374 (line in Coconut source)
    """
    teaserFieldWithSeparator :: String -> String -> Snapshot -> Context String
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(field)(key, lambda item: loadSnapshot(item.itemIdentifier, snapshot).__bind__(  #378 (line in Coconut source)
        lambda loaded: (maybe)(  #379 (line in Coconut source)
            fail(  #380 (line in Coconut source)
                f"Hakyll.Web.Template.Context: no teaser defined for {show(item.itemIdentifier)}"),  #381 (line in Coconut source)
            pure,  #383 (line in Coconut source)
        needlePrefix(separator, loaded.itemBody))))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(teaserFieldWithSeparator)  #370 (line in Coconut source)


__all__ = [  #388 (line in Coconut source)
    "ContextField",  #389 (line in Coconut source)
    "EmptyField",  #390 (line in Coconut source)
    "StringField",  #391 (line in Coconut source)
    "ListField",  #392 (line in Coconut source)
    "Context",  #393 (line in Coconut source)
    "field",  #394 (line in Coconut source)
    "boolField",  #395 (line in Coconut source)
    "boolFieldM",  #396 (line in Coconut source)
    "constField",  #397 (line in Coconut source)
    "listField",  #398 (line in Coconut source)
    "listFieldWith",  #399 (line in Coconut source)
    "functionField",  #400 (line in Coconut source)
    "mapContext",  #401 (line in Coconut source)
    "mapContextBy",  #402 (line in Coconut source)
    "missingField",  #403 (line in Coconut source)
    "snippetField",  #404 (line in Coconut source)
    "bodyField",  #405 (line in Coconut source)
    "metadataField",  #406 (line in Coconut source)
    "urlField",  #407 (line in Coconut source)
    "pathField",  #408 (line in Coconut source)
    "titleField",  #409 (line in Coconut source)
    "defaultContext",  #410 (line in Coconut source)
    "dateField",  #411 (line in Coconut source)
    "dateFieldWith",  #412 (line in Coconut source)
    "getItemUTC",  #413 (line in Coconut source)
    "getItemModificationTime",  #414 (line in Coconut source)
    "modificationTimeField",  #415 (line in Coconut source)
    "modificationTimeFieldWith",  #416 (line in Coconut source)
    "teaserField",  #417 (line in Coconut source)
    "teaserFieldWithSeparator"]  #418 (line in Coconut source)
