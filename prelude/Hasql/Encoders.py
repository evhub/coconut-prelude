#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3becef9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Hasql/Encoders.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Encoders: how a statement's parameters are written.

Params are put together with <>, each for a part of what the statement takes,
which contramap says how to get:

    data Person(name: str, age: Maybe[int])

    person: Params[Person] = (
        contramap(.name, param(nonNullable(text)))
        <> contramap(.age, param(nullable(int4)))
    )

The first one is $1. A Value is how one type's values are written, and a
parameter is either nonNullable, or takes a Maybe.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import builtins as _builtins  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.foldable import toList  #21 (line in Coconut source)
from prelude.base.show import show  #22 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Data.Aeson import encode as _as_json  #24 (line in Coconut source)
from prelude.Data.Aeson.Types import Value as _JSON  #25 (line in Coconut source)
from prelude.Data.IP import AddrRange  #26 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #27 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #28 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #29 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #29 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #30 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #30 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #30 (line in Coconut source)
from prelude.Data.UUID import UUID  #31 (line in Coconut source)
from prelude.Hasql.Internal import NonNullable  #32 (line in Coconut source)
from prelude.Hasql.Internal import Nullable  #32 (line in Coconut source)
from prelude.Hasql.Internal import NullableOrNot  #32 (line in Coconut source)
from prelude.Hasql.Internal import Resolver  #32 (line in Coconut source)
from prelude.Hasql.Internal import Typed  #32 (line in Coconut source)
from prelude.Hasql.Internal import TypeInfo  #32 (line in Coconut source)
from prelude.Hasql.Internal import TypeName  #32 (line in Coconut source)
from prelude.PostgreSQL.Binary import Encoding as _Binary  #35 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import AnyRange  #36 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Multirange  #36 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    _Names = _coconut.TypeAliasType("_Names", 'T.Tuple[TypeName, ...]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _Names = _coconut_type_alias('_Names', 'T.Tuple[TypeName, ...]', _coconut.globals())  #39 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.typing.Tuple['Typed', '_Names', '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_0], bytes]]', '_coconut.typing.Callable[[_coconut_typevar_A_0], str]', '_builtins.bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __match_args__ = ('tp', 'needs', 'encoder', 'shown', 'is_text')  #42 (line in Coconut source)
        def __new__(cls,  #42 (line in Coconut source)
            tp: 'Typed',  #43 (line in Coconut source)
            needs: '_Names',  #44 (line in Coconut source)
            encoder: '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_0], bytes]]',  #45 (line in Coconut source)
            shown: '_coconut.typing.Callable[[_coconut_typevar_A_0], str]',  #46 (line in Coconut source)
            is_text: '_builtins.bool'):  #47 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def tp(self) -> 'Typed':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def needs(self) -> '_Names':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def encoder(self) -> '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_0], bytes]]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def shown(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], str]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def is_text(self) -> '_builtins.bool':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.NamedTuple("Value", [("tp", 'Typed'), ("needs", '_Names'), ("encoder", '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_0], bytes]]'), ("shown", '_coconut.typing.Callable[[_coconut_typevar_A_0], str]'), ("is_text", '_builtins.bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class Value(_coconut_data_fields_Value[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
    """
    data Value a
    -- how values of one type are written, and shown in errors
    """  #52 (line in Coconut source)

    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('tp', 'needs', 'encoder', 'shown', 'is_text')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        tp: Typed  #42 (line in Coconut source)
        needs: _Names  #42 (line in Coconut source)
        encoder: _coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_0], bytes]]  #42 (line in Coconut source)
        shown: _coconut.typing.Callable[[_coconut_typevar_A_0], str]  #42 (line in Coconut source)
        is_text: _builtins.bool  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, needs, encoder, shown, is_text,) = _coconut.data_field_getters(5)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    def __new__(cls,  #42 (line in Coconut source)
        tp: Typed,  #43 (line in Coconut source)
        needs: _Names,  #44 (line in Coconut source)
        encoder: _coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_0], bytes]],  #45 (line in Coconut source)
        shown: _coconut.typing.Callable[[_coconut_typevar_A_0], str],  #46 (line in Coconut source)
        is_text: _builtins.bool=False):  #47 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tp, needs, encoder, shown, is_text))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #42 (line in Coconut source)
        _field_defaults = {"is_text": __new__.__defaults__[0]}  #42 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_0]) -> Value[_coconut_typevar_B_0]:  #54 (line in Coconut source)
        tp, needs, encoder, shown, is_text = self  #55 (line in Coconut source)
        return Value(tp, needs, lambda resolve: _coconut_base_compose(func, (encoder(resolve), 0, False)), _coconut_base_compose(func, (shown, 0, False)), is_text)  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'needs', 'encoder', 'shown', 'is_text'))  #56 (line in Coconut source)

def _primitive(  #59 (line in Coconut source)
    name: str,  #60 (line in Coconut source)
    encode: _coconut.typing.Callable[[T.Any], bytes],  #61 (line in Coconut source)
    is_text: _builtins.bool=False  #62 (line in Coconut source)
    ) -> Value[T.Any]:  #63 (line in Coconut source)
    return Value(Typed.known(name), (), const(encode), show, is_text)  #64 (line in Coconut source)


#: nonNullable :: encoder a -> NullableOrNot encoder a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primitive)  #59 (line in Coconut source)


nonNullable = NonNullable  #68 (line in Coconut source)

#: nullable :: encoder a -> NullableOrNot encoder (Maybe a)
nullable = Nullable  #71 (line in Coconut source)


# Parameters:


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields__Param(_coconut.typing.Tuple['Typed', '_Names', '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut.typing.Optional[bytes]]]', '_coconut.typing.Callable[[_coconut_typevar_A_1], str]', '_builtins.bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
        __match_args__ = ('tp', 'needs', 'encoder', 'shown', 'is_text')  #77 (line in Coconut source)
        def __new__(cls,  #77 (line in Coconut source)
            tp: 'Typed',  #78 (line in Coconut source)
            needs: '_Names',  #79 (line in Coconut source)
            encoder: '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut.typing.Optional[bytes]]]',  #80 (line in Coconut source)
            shown: '_coconut.typing.Callable[[_coconut_typevar_A_1], str]',  #81 (line in Coconut source)
            is_text: '_builtins.bool'):  #82 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def tp(self) -> 'Typed':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def needs(self) -> '_Names':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def encoder(self) -> '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut.typing.Optional[bytes]]]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def shown(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], str]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def is_text(self) -> '_builtins.bool':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields__Param(_coconut.NamedTuple("_Param", [("tp", 'Typed'), ("needs", '_Names'), ("encoder", '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut.typing.Optional[bytes]]]'), ("shown", '_coconut.typing.Callable[[_coconut_typevar_A_1], str]'), ("is_text", '_builtins.bool')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
class _Param(_coconut_data_fields__Param[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
    """One parameter, whose bytes are None if it's NULL."""  #84 (line in Coconut source)


    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('tp', 'needs', 'encoder', 'shown', 'is_text')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        tp: Typed  #77 (line in Coconut source)
        needs: _Names  #77 (line in Coconut source)
        encoder: _coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut.typing.Optional[bytes]]]  #77 (line in Coconut source)
        shown: _coconut.typing.Callable[[_coconut_typevar_A_1], str]  #77 (line in Coconut source)
        is_text: _builtins.bool  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, needs, encoder, shown, is_text,) = _coconut.data_field_getters(5)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'needs', 'encoder', 'shown', 'is_text'))  #77 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #101 (line in Coconut source)
if TYPE_CHECKING:  #87 (line in Coconut source)
    class _coconut_data_fields_Params(_coconut.typing.Tuple['T.Tuple[_Param[_coconut_typevar_A_2], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #87 (line in Coconut source)
        __match_args__ = ('columns',)  #87 (line in Coconut source)
        def __new__(cls, columns: 'T.Tuple[_Param[_coconut_typevar_A_2], ...]'):  #87 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def columns(self) -> 'T.Tuple[_Param[_coconut_typevar_A_2], ...]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    class _coconut_data_fields_Params(_coconut.NamedTuple("Params", [("columns", 'T.Tuple[_Param[_coconut_typevar_A_2], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #87 (line in Coconut source)
        __slots__ = ()  #87 (line in Coconut source)
class Params(_coconut_data_fields_Params[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #87 (line in Coconut source)
    """
    data Params a
    -- how all of a statement's parameters are made from one value; a Monoid,
    --  Contravariant, and Divisible
    """  #92 (line in Coconut source)

    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('columns',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        columns: T.Tuple[_Param[_coconut_typevar_A_2], ...]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

    def __mappend__(self, other: Params[_coconut_typevar_A_2]) -> Params[_coconut_typevar_A_2]:  #94 (line in Coconut source)
        return Params(  #94 (line in Coconut source)
            (*self.columns, *other.columns))  #95 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    def __mempty__() -> Params[T.Any]:  #99 (line in Coconut source)
        return Params(())  #99 (line in Coconut source)


    def __contramap__(  #101 (line in Coconut source)
        self,  #103 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_A_2]) -> Params[_coconut_typevar_B_1]:  #102 (line in Coconut source)
        return Params(tuple(  #101 (line in Coconut source)
            (_Param(tp, needs, _after(func, encoder), _coconut_base_compose(func, (shown, 0, False)), is_text)  #102 (line in Coconut source)
            for tp, needs, encoder, shown, is_text in self.columns)))  #103 (line in Coconut source)


    @staticmethod  #106 (line in Coconut source)
    def __conquer__() -> Params[T.Any]:  #107 (line in Coconut source)
        return Params(())  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __divide__(  #109 (line in Coconut source)
        self,  #110 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #111 (line in Coconut source)
        other: Params[T.Any]  #112 (line in Coconut source)
        ) -> Params[T.Any]:  #113 (line in Coconut source)
        return _coconut_tail_call_of(self.__contramap__(_coconut_base_compose(func, (_coconut.operator.itemgetter((0)), 0, False))).__mappend__)(other.__contramap__(_coconut_base_compose(func, (_coconut.operator.itemgetter((1)), 0, False))))  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns',))  #114 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #117 (line in Coconut source)

def _after(func: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_3], encoder: _coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_C_0]]) -> _coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_C_0]]:  #117 (line in Coconut source)
    return lambda resolve: _coconut_base_compose(func, (encoder(resolve), 0, False))  #118 (line in Coconut source)


#: noParams :: Params ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #117 (line in Coconut source)


noParams: Params[T.Any] = Params(())  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #125 (line in Coconut source)
    @_coconut.typing.overload  #125 (line in Coconut source)
    def param(column: NonNullable[Value[_coconut_typevar_A_4]]) -> Params[_coconut_typevar_A_4]:  #125 (line in Coconut source)
        """
    param :: NullableOrNot Value a -> Params a
    """  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(column, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(column, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            elif _coconut.isinstance(column, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #125 (line in Coconut source)
                _coconut.match_unhandled(column)  #125 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(column))[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, Value):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #125 (line in Coconut source)
            elif _coconut.isinstance(column, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #125 (line in Coconut source)
                _coconut.match_unhandled(column)  #125 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(column))[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, Value):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(column)  #125 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        if _coconut.isinstance(column, NonNullable) and _coconut.bool():  #131 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(column))[0]  #131 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Value)  #131 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_0.tp  #131 (line in Coconut source)
            _coconut_case_needs_0 = _coconut_case_item_0.needs  #131 (line in Coconut source)
            _coconut_case_encoder_0 = _coconut_case_item_0.encoder  #131 (line in Coconut source)
            _coconut_case_shown_0 = _coconut_case_item_0.shown  #131 (line in Coconut source)
            _coconut_case_is_text_0 = _coconut_case_item_0.is_text  #131 (line in Coconut source)
            return Params((  #131 (line in Coconut source)
                _Param(_coconut_case_tp_0, _coconut_case_needs_0, _coconut_case_encoder_0, _coconut_case_shown_0, _coconut_case_is_text_0),))  #132 (line in Coconut source)
        if _coconut.isinstance(column, Nullable) and _coconut.bool():  #134 (line in Coconut source)
            raise _coconut.NotImplementedError  #134 (line in Coconut source)
        raise _coconut.NotImplementedError  #125 (line in Coconut source)
    @_coconut.typing.overload  #125 (line in Coconut source)
    def param(column: Nullable[Value[_coconut_typevar_A_4]]) -> Params[Maybe[_coconut_typevar_A_4]]:  #125 (line in Coconut source)
        """
    param :: NullableOrNot Value a -> Params a
    """  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_1_0() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(column, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(column, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            elif _coconut.isinstance(column, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #125 (line in Coconut source)
                _coconut.match_unhandled(column)  #125 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(column))[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, Value):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #125 (line in Coconut source)
            elif _coconut.isinstance(column, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #125 (line in Coconut source)
                _coconut.match_unhandled(column)  #125 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(column))[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, Value):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(column)  #125 (line in Coconut source)
        if _coconut.isinstance(column, NonNullable) and _coconut.bool():  #131 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), _coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(column))[0]  #131 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Value)  #131 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_1.tp  #131 (line in Coconut source)
            _coconut_case_needs_0 = _coconut_case_item_1.needs  #131 (line in Coconut source)
            _coconut_case_encoder_0 = _coconut_case_item_1.encoder  #131 (line in Coconut source)
            _coconut_case_shown_0 = _coconut_case_item_1.shown  #131 (line in Coconut source)
            _coconut_case_is_text_0 = _coconut_case_item_1.is_text  #131 (line in Coconut source)
            return Params((  #131 (line in Coconut source)
                _Param(_coconut_case_tp_0, _coconut_case_needs_0, _coconut_case_encoder_0, _coconut_case_shown_0, _coconut_case_is_text_0),))  #132 (line in Coconut source)
        if _coconut.isinstance(column, Nullable) and _coconut.bool():  #134 (line in Coconut source)
            raise _coconut.NotImplementedError  #134 (line in Coconut source)
        raise _coconut.NotImplementedError  #125 (line in Coconut source)
    def param(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """
    param :: NullableOrNot Value a -> Params a
    """  #125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #125 (line in Coconut source)
    def param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """
    param :: NullableOrNot Value a -> Params a
    """  #125 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NonNullable if TYPE_CHECKING or _coconut_type(NonNullable) is _coconut_type else _coconut_checkable(NonNullable)):  #131 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #131 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #131 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Value):  #131 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Value and _coconut.len(_coconut_match_temp_2) == 5 else _coconut_match_data_fields(_coconut_match_temp_2, Value, 'Value', 5)  #131 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #131 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_3[0]  #131 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_3[1]  #131 (line in Coconut source)
                                _coconut_match_set_name_encoder = _coconut_match_temp_3[2]  #131 (line in Coconut source)
                                _coconut_match_set_name_shown = _coconut_match_temp_3[3]  #131 (line in Coconut source)
                                _coconut_match_set_name_is_text = _coconut_match_temp_3[4]  #131 (line in Coconut source)
                                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                    _coconut_match_check_0 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #131 (line in Coconut source)
                        _coconut_match_check_0 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, NonNullable, 'NonNullable', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #131 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #131 (line in Coconut source)
                encoder = _coconut_match_set_name_encoder  #131 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #131 (line in Coconut source)
                is_text = _coconut_match_set_name_is_text  #131 (line in Coconut source)

                return Params((  #131 (line in Coconut source)
                    _Param(tp, needs, encoder, shown, is_text),))  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nullable if TYPE_CHECKING or _coconut_type(Nullable) is _coconut_type else _coconut_checkable(Nullable)):  #134 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #134 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #134 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Value):  #134 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Value and _coconut.len(_coconut_match_temp_6) == 5 else _coconut_match_data_fields(_coconut_match_temp_6, Value, 'Value', 5)  #134 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #134 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_7[0]  #134 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_7[1]  #134 (line in Coconut source)
                                _coconut_match_set_name_encoder = _coconut_match_temp_7[2]  #134 (line in Coconut source)
                                _coconut_match_set_name_shown = _coconut_match_temp_7[3]  #134 (line in Coconut source)
                                _coconut_match_set_name_is_text = _coconut_match_temp_7[4]  #134 (line in Coconut source)
                                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                    _coconut_match_check_0 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #134 (line in Coconut source)
                        _coconut_match_check_0 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nullable, 'Nullable', 1, ())  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #134 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #134 (line in Coconut source)
                encoder = _coconut_match_set_name_encoder  #134 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #134 (line in Coconut source)
                is_text = _coconut_match_set_name_is_text  #134 (line in Coconut source)

                return Params((_Param(  #134 (line in Coconut source)
                    tp,  #135 (line in Coconut source)
                    needs,  #136 (line in Coconut source)
                    lambda resolve: _coconut_partial(maybe, None, encoder(resolve)),  #137 (line in Coconut source)
                    _coconut_partial(maybe, "null", shown),  #138 (line in Coconut source)
                    is_text),))  #139 (line in Coconut source)


        # Types:


        #: bool :: Value Bool

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def param[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #125 (line in Coconut source)




bool: Value[_builtins.bool] = _primitive("bool", _Binary.bool)  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)
#: int2 :: Value Int16
int2: Value[int] = _primitive("int2", _Binary.int2_int16)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
#: int4 :: Value Int32
int4: Value[int] = _primitive("int4", _Binary.int4_int32)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
#: int8 :: Value Int64
int8: Value[int] = _primitive("int8", _Binary.int8_int64)  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
#: float4 :: Value Float
float4: Value[float] = _primitive("float4", _Binary.float4)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
#: float8 :: Value Double
float8: Value[float] = _primitive("float8", _Binary.float8)  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
#: numeric :: Value Scientific
numeric: Value[Scientific] = _primitive("numeric", _Binary.numeric)  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
#: char :: Value Char -- any character, as a text
char: Value[str] = _primitive("text", _Binary.char_utf8)  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)
#: text :: Value Text
text: Value[str] = _primitive("text", _Binary.text_strict)  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
#: varchar :: Value Text
varchar: Value[str] = _primitive("varchar", _Binary.text_strict)  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)
#: bpchar :: Value Text -- what SQL calls char(n)
bpchar: Value[str] = _primitive("bpchar", _Binary.text_strict)  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)
#: bytea :: Value ByteString
bytea: Value[bytes] = _primitive("bytea", _Binary.bytea_strict)  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
#: date :: Value Day
date: Value[Day] = _primitive("date", _Binary.date)  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)
#: timestamp :: Value LocalTime
timestamp: Value[LocalTime] = _primitive("timestamp", _Binary.timestamp_int)  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)
#: timestamptz :: Value UTCTime
timestamptz: Value[UTCTime] = _primitive("timestamptz", _Binary.timestamptz_int)  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
#: time :: Value TimeOfDay
time: Value[TimeOfDay] = _primitive("time", _Binary.time_int)  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)
#: timetz :: Value (TimeOfDay, TimeZone)
timetz: Value[(_coconut.typing.Tuple[TimeOfDay, TimeZone])] = _primitive("timetz", _Binary.timetz_int)  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)
#: interval :: Value DiffTime
interval: Value[DiffTime] = _primitive("interval", _Binary.interval_int)  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)
#: uuid :: Value UUID
uuid: Value[UUID] = _primitive("uuid", _Binary.uuid)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)
#: inet :: Value IPRange
inet: Value[AddrRange[T.Any]] = _primitive("inet", _Binary.inet)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)
#: macaddr :: Value (Word8, Word8, Word8, Word8, Word8, Word8)
macaddr: Value[_coconut.typing.Sequence[int]] = _primitive("macaddr", _Binary.macaddr)  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
#: json :: Value Aeson.Value
json: Value[_JSON] = _primitive("json", _as_json)  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
#: jsonBytes :: Value ByteString -- of JSON that's already encoded
jsonBytes: Value[bytes] = _primitive("json", _Binary.json_bytes)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
#: jsonLazyBytes :: Value L.ByteString
jsonLazyBytes = jsonBytes  #193 (line in Coconut source)
#: jsonb :: Value Aeson.Value
jsonb: Value[_JSON] = _primitive("jsonb", _Binary.jsonb_ast)  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)
#: jsonbBytes :: Value ByteString
jsonbBytes: Value[bytes] = _primitive("jsonb", _Binary.jsonb_bytes)  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
#: jsonbLazyBytes :: Value L.ByteString
jsonbLazyBytes = jsonbBytes  #199 (line in Coconut source)

#: int4range :: Value (Range Int32)
int4range: Value[AnyRange[int]] = _primitive("int4range", _Binary.int4range)  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)
#: int8range :: Value (Range Int64)
int8range: Value[AnyRange[int]] = _primitive("int8range", _Binary.int8range)  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)
#: numrange :: Value (Range Scientific)
numrange: Value[AnyRange[Scientific]] = _primitive("numrange", _Binary.numrange)  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)
#: tsrange :: Value (Range LocalTime)
tsrange: Value[AnyRange[LocalTime]] = _primitive("tsrange", _Binary.tsrange_int)  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)
#: tstzrange :: Value (Range UTCTime)
tstzrange: Value[AnyRange[UTCTime]] = _primitive("tstzrange", _Binary.tstzrange_int)  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)
#: daterange :: Value (Range Day)
daterange: Value[AnyRange[Day]] = _primitive("daterange", _Binary.daterange)  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)
#: int4multirange :: Value (Multirange Int32)
int4multirange: Value[Multirange[int]] = _primitive(  #214 (line in Coconut source)
    "int4multirange", _Binary.int4multirange)  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)
#: int8multirange :: Value (Multirange Int64)
int8multirange: Value[Multirange[int]] = _primitive(  #218 (line in Coconut source)
    "int8multirange", _Binary.int8multirange)  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)
#: nummultirange :: Value (Multirange Scientific)
nummultirange: Value[Multirange[Scientific]] = _primitive(  #222 (line in Coconut source)
    "nummultirange", _Binary.nummultirange)  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)
#: tsmultirange :: Value (Multirange LocalTime)
tsmultirange: Value[Multirange[LocalTime]] = _primitive(  #226 (line in Coconut source)
    "tsmultirange", _Binary.tsmultirange_int)  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)
#: tstzmultirange :: Value (Multirange UTCTime)
tstzmultirange: Value[Multirange[UTCTime]] = _primitive(  #230 (line in Coconut source)
    "tstzmultirange", _Binary.tstzmultirange_int)  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
#: datemultirange :: Value (Multirange Day)
datemultirange: Value[Multirange[Day]] = _primitive(  #234 (line in Coconut source)
    "datemultirange", _Binary.datemultirange)  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)


#: unknown :: Value ByteString
#: -- something in PostgreSQL's text format, whose type is whatever fits
unknown: Value[bytes] = _primitive("unknown", _Binary.bytea_strict, True)  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)

#: citext :: Value Text -- text without regard to case, of that extension
citext: Value[str] = Value(  #244 (line in Coconut source)
    Typed(nothing, "citext", None),  #245 (line in Coconut source)
    ((nothing, "citext"),),  #246 (line in Coconut source)
    const(_Binary.text_strict),  #247 (line in Coconut source)
    show)  #248 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #252 (line in Coconut source)

def enum(schema: Maybe[str], name: str, func: _coconut.typing.Callable[[_coconut_typevar_A_5], str]) -> Value[_coconut_typevar_A_5]:  #252 (line in Coconut source)
    """
    enum :: Maybe Text -> Text -> (a -> Text) -> Value a
    -- a type made with "create type ... as enum", by its schema (Nothing for
    --  the usual ones) and name, from the labels that func gives
    """  #257 (line in Coconut source)
    _coconut_where_tp_0 = Typed(schema, name, None)  #259 (line in Coconut source)


    return Value(_coconut_where_tp_0, _coconut_where_tp_0.needs, const(_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), 0, False))), func)  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #252 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #262 (line in Coconut source)

def custom(  #262 (line in Coconut source)
    schema: Maybe[str],  #263 (line in Coconut source)
    name: str,  #264 (line in Coconut source)
    oids: Maybe[TypeInfo],  #265 (line in Coconut source)
    required: _coconut.typing.Sequence[TypeName],  #266 (line in Coconut source)
    encode: _coconut.typing.Callable[[Resolver, _coconut_typevar_A_6], bytes],  #267 (line in Coconut source)
    render: _coconut.typing.Callable[[_coconut_typevar_A_6], str]  #268 (line in Coconut source)
    ) -> Value[_coconut_typevar_A_6]:  #269 (line in Coconut source)
    """
    custom :: Maybe Text -> Text -> Maybe (Word32, Word32) -> [(Maybe Text, Text)]
        -> (((Maybe Text, Text) -> (Word32, Word32)) -> a -> ByteString) -> (a -> Text) -> Value a
    -- a type by its name, its numbers if they're known (its own, and that of
    --  arrays of it), and the names of other types whose numbers encode asks for
    """  #275 (line in Coconut source)
    _coconut_where_tp_1 = Typed(schema, name, maybe(None, ident, oids))  #277 (line in Coconut source)


    #: hstore :: Foldable foldable => Value (foldable (Text, Maybe Text))
    #: -- a mapping of texts, or a list of pairs, of that extension
    return Value(_coconut_where_tp_1, (*required, *_coconut_where_tp_1.needs), lambda resolve: _coconut_partial(encode, resolve), render)  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(custom)  #262 (line in Coconut source)


hstore: Value[T.Any] = Value(  #282 (line in Coconut source)
    Typed(nothing, "hstore", None),  #283 (line in Coconut source)
    ((nothing, "hstore"),),  #284 (line in Coconut source)
    const(lambda pairs: _Binary.hStore_foldable(_items(pairs))),  #285 (line in Coconut source)
    lambda pairs: "hstore({})".format(", ".join(  #286 (line in Coconut source)
        [f"({show(key)}, {maybe('NULL', show, value)})" for key, value in _items(pairs)])))  #287 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #282 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _items(pairs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #292 (line in Coconut source)
    if (isinstance)(pairs, T.Mapping):  #293 (line in Coconut source)
        return _coconut_tail_call_of(pairs.items)()  #293 (line in Coconut source)
    return _coconut_tail_call_of(toList)(pairs)  #293 (line in Coconut source)


# Arrays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #292 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #299 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #310 (line in Coconut source)
if TYPE_CHECKING:  #299 (line in Coconut source)
    class _coconut_data_fields_Array(_coconut.typing.Tuple['Typed', '_Names', '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_7], _Binary.Array]]', '_coconut.typing.Callable[[_coconut_typevar_A_7], str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #299 (line in Coconut source)
        __match_args__ = ('tp', 'needs', 'encoder', 'shown')  #299 (line in Coconut source)
        def __new__(cls,  #299 (line in Coconut source)
            tp: 'Typed',  #300 (line in Coconut source)
            needs: '_Names',  #301 (line in Coconut source)
            encoder: '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_7], _Binary.Array]]',  #302 (line in Coconut source)
            shown: '_coconut.typing.Callable[[_coconut_typevar_A_7], str]'):  #303 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #299 (line in Coconut source)
        @_coconut.property  #299 (line in Coconut source)
        def tp(self) -> 'Typed':  #299 (line in Coconut source)
            raise _coconut.NotImplementedError()  #299 (line in Coconut source)
        @_coconut.property  #299 (line in Coconut source)
        def needs(self) -> '_Names':  #299 (line in Coconut source)
            raise _coconut.NotImplementedError()  #299 (line in Coconut source)
        @_coconut.property  #299 (line in Coconut source)
        def encoder(self) -> '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_7], _Binary.Array]]':  #299 (line in Coconut source)
            raise _coconut.NotImplementedError()  #299 (line in Coconut source)
        @_coconut.property  #299 (line in Coconut source)
        def shown(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_7], str]':  #299 (line in Coconut source)
            raise _coconut.NotImplementedError()  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    class _coconut_data_fields_Array(_coconut.NamedTuple("Array", [("tp", 'Typed'), ("needs", '_Names'), ("encoder", '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_7], _Binary.Array]]'), ("shown", '_coconut.typing.Callable[[_coconut_typevar_A_7], str]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #299 (line in Coconut source)
        __slots__ = ()  #299 (line in Coconut source)
class Array(_coconut_data_fields_Array[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #299 (line in Coconut source)
    """
    data Array a
    -- how an array is written, made from an element by adding dimensions
    """  #308 (line in Coconut source)

    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ('tp', 'needs', 'encoder', 'shown')  #299 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        tp: Typed  #299 (line in Coconut source)
        needs: _Names  #299 (line in Coconut source)
        encoder: _coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_7], _Binary.Array]]  #299 (line in Coconut source)
        shown: _coconut.typing.Callable[[_coconut_typevar_A_7], str]  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #299 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, needs, encoder, shown,) = _coconut.data_field_getters(4)  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_7]) -> Array[_coconut_typevar_B_3]:  #310 (line in Coconut source)
        tp, needs, encoder, shown = self  #311 (line in Coconut source)
        return Array(tp, needs, lambda resolve: _coconut_base_compose(func, (encoder(resolve), 0, False)), _coconut_base_compose(func, (shown, 0, False)))  #312 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'needs', 'encoder', 'shown'))  #312 (line in Coconut source)

if TYPE_CHECKING:  #315 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #315 (line in Coconut source)
    @_coconut.typing.overload  #315 (line in Coconut source)
    def element(value: NonNullable[Value[_coconut_typevar_A_8]]) -> Array[_coconut_typevar_A_8]:  #315 (line in Coconut source)
        """
    element :: NullableOrNot Value a -> Array a
    """  #315 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #315 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #315 (line in Coconut source)
                pass  #315 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #315 (line in Coconut source)
                _coconut.match_unhandled(value)  #315 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, Value):  #315 (line in Coconut source)
                    pass  #315 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #315 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #315 (line in Coconut source)
                _coconut.match_unhandled(value)  #315 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_5, Value):  #315 (line in Coconut source)
                    pass  #315 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #315 (line in Coconut source)
            else:  #315 (line in Coconut source)
                _coconut.match_must_be_total(value)  #315 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        if _coconut.isinstance(value, NonNullable) and _coconut.bool():  #321 (line in Coconut source)
            raise _coconut.NotImplementedError  #321 (line in Coconut source)
        if _coconut.isinstance(value, Nullable) and _coconut.bool():  #324 (line in Coconut source)
            raise _coconut.NotImplementedError  #324 (line in Coconut source)
        raise _coconut.NotImplementedError  #315 (line in Coconut source)
    @_coconut.typing.overload  #315 (line in Coconut source)
    def element(value: Nullable[Value[_coconut_typevar_A_8]]) -> Array[Maybe[_coconut_typevar_A_8]]:  #315 (line in Coconut source)
        """
    element :: NullableOrNot Value a -> Array a
    """  #315 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_1_1() -> None:  #315 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #315 (line in Coconut source)
                pass  #315 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #315 (line in Coconut source)
                _coconut.match_unhandled(value)  #315 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_6, Value):  #315 (line in Coconut source)
                    pass  #315 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #315 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #315 (line in Coconut source)
                _coconut.match_unhandled(value)  #315 (line in Coconut source)
                _coconut_exhaustiveness_field_7 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_7, Value):  #315 (line in Coconut source)
                    pass  #315 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #315 (line in Coconut source)
            else:  #315 (line in Coconut source)
                _coconut.match_must_be_total(value)  #315 (line in Coconut source)
        return _coconut.typing.cast(_coconut.typing.Any, ...)  #315 (line in Coconut source)
    def element(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)
        """
    element :: NullableOrNot Value a -> Array a
    """  #315 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #315 (line in Coconut source)
else:  #315 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #315 (line in Coconut source)
    def element(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)
        """
    element :: NullableOrNot Value a -> Array a
    """  #315 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
        if not _coconut_match_check_1:  #321 (line in Coconut source)
            if _coconut_match_args_len == 1:  #321 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, NonNullable if TYPE_CHECKING or _coconut_type(NonNullable) is _coconut_type else _coconut_checkable(NonNullable)):  #321 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #321 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #321 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Value):  #321 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Value and _coconut.len(_coconut_match_temp_10) == 5 else _coconut_match_data_fields(_coconut_match_temp_10, Value, 'Value', 5)  #321 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #321 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_11[0]  #321 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_11[1]  #321 (line in Coconut source)
                                _coconut_match_set_name_encoder = _coconut_match_temp_11[2]  #321 (line in Coconut source)
                                _coconut_match_set_name_shown = _coconut_match_temp_11[3]  #321 (line in Coconut source)
                                if not _coconut_match_kwargs:  #321 (line in Coconut source)
                                    _coconut_match_check_1 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #321 (line in Coconut source)
                        _coconut_match_check_1 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, NonNullable, 'NonNullable', 1, ())  #321 (line in Coconut source)
            if _coconut_match_check_1:  #321 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #321 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #321 (line in Coconut source)
                encoder = _coconut_match_set_name_encoder  #321 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #321 (line in Coconut source)

                return Array(  #321 (line in Coconut source)
                    tp, needs, lambda resolve: _coconut_base_compose(encoder(resolve), (_Binary.encodingArray, 0, False)), shown)  #322 (line in Coconut source)

        if not _coconut_match_check_1:  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Nullable if TYPE_CHECKING or _coconut_type(Nullable) is _coconut_type else _coconut_checkable(Nullable)):  #324 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #324 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #324 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Value):  #324 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Value and _coconut.len(_coconut_match_temp_14) == 5 else _coconut_match_data_fields(_coconut_match_temp_14, Value, 'Value', 5)  #324 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #324 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_15[0]  #324 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_15[1]  #324 (line in Coconut source)
                                _coconut_match_set_name_encoder = _coconut_match_temp_15[2]  #324 (line in Coconut source)
                                _coconut_match_set_name_shown = _coconut_match_temp_15[3]  #324 (line in Coconut source)
                                if not _coconut_match_kwargs:  #324 (line in Coconut source)
                                    _coconut_match_check_1 = True  #324 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #324 (line in Coconut source)
                        _coconut_match_check_1 = None  #324 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Nullable, 'Nullable', 1, ())  #324 (line in Coconut source)
            if _coconut_match_check_1:  #324 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #324 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #324 (line in Coconut source)
                encoder = _coconut_match_set_name_encoder  #324 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #324 (line in Coconut source)

                return Array(  #324 (line in Coconut source)
                    tp,  #325 (line in Coconut source)
                    needs,  #326 (line in Coconut source)
                    lambda resolve: _coconut_partial(maybe, _Binary.nullArray, _coconut_base_compose(encoder(resolve), (_Binary.encodingArray, 0, False))),  #327 (line in Coconut source)
                    _coconut_partial(maybe, "null", shown))  #328 (line in Coconut source)



        if not _coconut_match_check_1:  #315 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def element[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #315 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #332 (line in Coconut source)

def dimension(inner: Array[_coconut_typevar_A_9]) -> Array[_coconut.typing.Iterable[_coconut_typevar_A_9]]:  #332 (line in Coconut source)
    """
    dimension :: (forall a. (a -> b -> a) -> a -> c -> a) -> Array b -> Array c
    -- an array of those, from anything Foldable
    """  #336 (line in Coconut source)
    tp, needs, encoder, shown = inner  #337 (line in Coconut source)
    return Array(  #338 (line in Coconut source)
        tp._replace(dimensions=tp.dimensions + 1),  #339 (line in Coconut source)
        needs,  #340 (line in Coconut source)
        lambda resolve: _coconut_partial(_Binary.dimensionArray, encoder(resolve)),  #341 (line in Coconut source)
        lambda xs: f"[{', '.join([shown(x) for x in toList(xs)])}]")  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimension)  #332 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #346 (line in Coconut source)

def array(contents: Array[_coconut_typevar_A_10]) -> Value[_coconut_typevar_A_10]:  #346 (line in Coconut source)
    """
    array :: Array a -> Value a

        matrix = array(dimension(dimension(element(nonNullable(float8)))))
    """  #351 (line in Coconut source)
    tp, needs, encoder, shown = contents  #352 (line in Coconut source)
    return Value(  #353 (line in Coconut source)
        tp,  #354 (line in Coconut source)
        needs,  #355 (line in Coconut source)
        lambda resolve: _coconut_base_compose(encoder(resolve), (_coconut_partial(_Binary.array, tp.element_oid(resolve)), 0, False)),  #356 (line in Coconut source)
        shown)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #346 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def foldableArray(value: NullableOrNot[Value[T.Any]]) -> Value[T.Any]:  #361 (line in Coconut source)
    """
    foldableArray :: Foldable foldable => NullableOrNot Value element -> Value (foldable element)
    -- an array of one dimension
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(array)(dimension(element(value)))  #366 (line in Coconut source)


# Composite types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldableArray)  #361 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #394 (line in Coconut source)
if TYPE_CHECKING:  #372 (line in Coconut source)
    class _coconut_data_fields_Composite(_coconut.typing.Tuple['_Names', '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_11], _Binary.Composite]]', '_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut.typing.Sequence[str]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_11]):  #372 (line in Coconut source)
        __match_args__ = ('needs', 'encoder', 'shown')  #372 (line in Coconut source)
        def __new__(cls,  #372 (line in Coconut source)
            needs: '_Names',  #373 (line in Coconut source)
            encoder: '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_11], _Binary.Composite]]',  #374 (line in Coconut source)
            shown: '_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut.typing.Sequence[str]]'):  #375 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #372 (line in Coconut source)
        @_coconut.property  #372 (line in Coconut source)
        def needs(self) -> '_Names':  #372 (line in Coconut source)
            raise _coconut.NotImplementedError()  #372 (line in Coconut source)
        @_coconut.property  #372 (line in Coconut source)
        def encoder(self) -> '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_11], _Binary.Composite]]':  #372 (line in Coconut source)
            raise _coconut.NotImplementedError()  #372 (line in Coconut source)
        @_coconut.property  #372 (line in Coconut source)
        def shown(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut.typing.Sequence[str]]':  #372 (line in Coconut source)
            raise _coconut.NotImplementedError()  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    class _coconut_data_fields_Composite(_coconut.NamedTuple("Composite", [("needs", '_Names'), ("encoder", '_coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_11], _Binary.Composite]]'), ("shown", '_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut.typing.Sequence[str]]')]), _coconut.typing.Generic[_coconut_typevar_A_11]):  #372 (line in Coconut source)
        __slots__ = ()  #372 (line in Coconut source)
class Composite(_coconut_data_fields_Composite[_coconut_typevar_A_11], _coconut.typing.Generic[_coconut_typevar_A_11]):  #372 (line in Coconut source)
    """
    data Composite a
    -- how the fields of a composite type are written, put together as Params are
    """  #380 (line in Coconut source)

    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('needs', 'encoder', 'shown')  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        needs: _Names  #372 (line in Coconut source)
        encoder: _coconut.typing.Callable[[Resolver], _coconut.typing.Callable[[_coconut_typevar_A_11], _Binary.Composite]]  #372 (line in Coconut source)
        shown: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut.typing.Sequence[str]]  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (needs, encoder, shown,) = _coconut.data_field_getters(3)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)

    def __mappend__(self, other: Composite[_coconut_typevar_A_11]) -> Composite[_coconut_typevar_A_11]:  #382 (line in Coconut source)
        needs, encoder, shown = self  #383 (line in Coconut source)
        return Composite(  #384 (line in Coconut source)
            (*needs, *other.needs),  #385 (line in Coconut source)
            lambda resolve: _coconut_partial(_both_fields, encoder(resolve), other.encoder(resolve)),  #386 (line in Coconut source)
            lambda x: [*shown(x), *other.shown(x)])  #387 (line in Coconut source)


    @staticmethod  #390 (line in Coconut source)
    def __mempty__() -> Composite[T.Any]:  #391 (line in Coconut source)
        return Composite((), const(const(_Binary.Composite(0, b""))), const([]))  #392 (line in Coconut source)


    def __contramap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_4], _coconut_typevar_A_11]) -> Composite[_coconut_typevar_B_4]:  #394 (line in Coconut source)
        needs, encoder, shown = self  #395 (line in Coconut source)
        return Composite(needs, lambda resolve: _coconut_base_compose(func, (encoder(resolve), 0, False)), _coconut_base_compose(func, (shown, 0, False)))  #396 (line in Coconut source)


    @staticmethod  #398 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def __conquer__() -> Composite[T.Any]:  #399 (line in Coconut source)
        return _coconut_tail_call_of(Composite.__mempty__)()  #399 (line in Coconut source)


    @_coconut_tco  #401 (line in Coconut source)
    def __divide__(  #401 (line in Coconut source)
        self,  #402 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #403 (line in Coconut source)
        other: Composite[T.Any]  #404 (line in Coconut source)
        ) -> Composite[T.Any]:  #405 (line in Coconut source)
        return _coconut_tail_call_of(self.__contramap__(_coconut_base_compose(func, (_coconut.operator.itemgetter((0)), 0, False))).__mappend__)(other.__contramap__(_coconut_base_compose(func, (_coconut.operator.itemgetter((1)), 0, False))))  #406 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('needs', 'encoder', 'shown'))  #406 (line in Coconut source)

_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #409 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def _both_fields(first: _coconut.typing.Callable[[_coconut_typevar_A_12],  #409 (line in Coconut source)
    _Binary.Composite],  #410 (line in Coconut source)
    second: _coconut.typing.Callable[[_coconut_typevar_A_12], _Binary.Composite],  #411 (line in Coconut source)
    x:  #412 (line in Coconut source)
    _coconut_typevar_A_12) -> _Binary.Composite:  #413 (line in Coconut source)
    return _coconut_tail_call_of(first(x).__mappend__)(second(x))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both_fields)  #409 (line in Coconut source)


if TYPE_CHECKING:  #416 (line in Coconut source)
    _coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #416 (line in Coconut source)
    @_coconut.typing.overload  #416 (line in Coconut source)
    def field(value: NonNullable[Value[_coconut_typevar_A_13]]) -> Composite[_coconut_typevar_A_13]:  #416 (line in Coconut source)
        """
    field :: NullableOrNot Value a -> Composite a
    """  #416 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #416 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #416 (line in Coconut source)
                pass  #416 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #416 (line in Coconut source)
                _coconut.match_unhandled(value)  #416 (line in Coconut source)
                _coconut_exhaustiveness_field_8 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_8, Value):  #416 (line in Coconut source)
                    pass  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_8)  #416 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #416 (line in Coconut source)
                _coconut.match_unhandled(value)  #416 (line in Coconut source)
                _coconut_exhaustiveness_field_9 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_9, Value):  #416 (line in Coconut source)
                    pass  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_9)  #416 (line in Coconut source)
            else:  #416 (line in Coconut source)
                _coconut.match_must_be_total(value)  #416 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        if _coconut.isinstance(value, NonNullable) and _coconut.bool():  #422 (line in Coconut source)
            raise _coconut.NotImplementedError  #422 (line in Coconut source)
        if _coconut.isinstance(value, Nullable) and _coconut.bool():  #427 (line in Coconut source)
            raise _coconut.NotImplementedError  #427 (line in Coconut source)
        raise _coconut.NotImplementedError  #416 (line in Coconut source)
    @_coconut.typing.overload  #416 (line in Coconut source)
    def field(value: Nullable[Value[_coconut_typevar_A_13]]) -> Composite[Maybe[_coconut_typevar_A_13]]:  #416 (line in Coconut source)
        """
    field :: NullableOrNot Value a -> Composite a
    """  #416 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_1_2() -> None:  #416 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #416 (line in Coconut source)
                pass  #416 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #416 (line in Coconut source)
                _coconut.match_unhandled(value)  #416 (line in Coconut source)
                _coconut_exhaustiveness_field_10 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_10, Value):  #416 (line in Coconut source)
                    pass  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_10)  #416 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #416 (line in Coconut source)
                _coconut.match_unhandled(value)  #416 (line in Coconut source)
                _coconut_exhaustiveness_field_11 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_11, Value):  #416 (line in Coconut source)
                    pass  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_11)  #416 (line in Coconut source)
            else:  #416 (line in Coconut source)
                _coconut.match_must_be_total(value)  #416 (line in Coconut source)
        return _coconut.typing.cast(_coconut.typing.Any, ...)  #416 (line in Coconut source)
    def field(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)
        """
    field :: NullableOrNot Value a -> Composite a
    """  #416 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #416 (line in Coconut source)
    def field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)
        """
    field :: NullableOrNot Value a -> Composite a
    """  #416 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        if not _coconut_match_check_2:  #422 (line in Coconut source)
            if _coconut_match_args_len == 1:  #422 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #422 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NonNullable if TYPE_CHECKING or _coconut_type(NonNullable) is _coconut_type else _coconut_checkable(NonNullable)):  #422 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #422 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #422 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Value):  #422 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Value and _coconut.len(_coconut_match_temp_18) == 5 else _coconut_match_data_fields(_coconut_match_temp_18, Value, 'Value', 5)  #422 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #422 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_19[0]  #422 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_19[1]  #422 (line in Coconut source)
                                _coconut_match_set_name_encoder = _coconut_match_temp_19[2]  #422 (line in Coconut source)
                                _coconut_match_set_name_shown = _coconut_match_temp_19[3]  #422 (line in Coconut source)
                                if not _coconut_match_kwargs:  #422 (line in Coconut source)
                                    _coconut_match_check_2 = True  #422 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #422 (line in Coconut source)
                        _coconut_match_check_2 = None  #422 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, NonNullable, 'NonNullable', 1, ())  #422 (line in Coconut source)
            if _coconut_match_check_2:  #422 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #422 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #422 (line in Coconut source)
                encoder = _coconut_match_set_name_encoder  #422 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #422 (line in Coconut source)

                return Composite(  #422 (line in Coconut source)
                    needs,  #423 (line in Coconut source)
                    lambda resolve: _coconut_base_compose(encoder(resolve), (_coconut_partial(_Binary.field, tp.oid(resolve)), 0, False)),  #424 (line in Coconut source)
                    lambda x: [shown(x),])  #425 (line in Coconut source)

        if not _coconut_match_check_2:  #427 (line in Coconut source)
            if _coconut_match_args_len == 1:  #427 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Nullable if TYPE_CHECKING or _coconut_type(Nullable) is _coconut_type else _coconut_checkable(Nullable)):  #427 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #427 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21[0]  #427 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, Value):  #427 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Value and _coconut.len(_coconut_match_temp_22) == 5 else _coconut_match_data_fields(_coconut_match_temp_22, Value, 'Value', 5)  #427 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #427 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_23[0]  #427 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_23[1]  #427 (line in Coconut source)
                                _coconut_match_set_name_encoder = _coconut_match_temp_23[2]  #427 (line in Coconut source)
                                _coconut_match_set_name_shown = _coconut_match_temp_23[3]  #427 (line in Coconut source)
                                if not _coconut_match_kwargs:  #427 (line in Coconut source)
                                    _coconut_match_check_2 = True  #427 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #427 (line in Coconut source)
                        _coconut_match_check_2 = None  #427 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_20, Nullable, 'Nullable', 1, ())  #427 (line in Coconut source)
            if _coconut_match_check_2:  #427 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #427 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #427 (line in Coconut source)
                encoder = _coconut_match_set_name_encoder  #427 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #427 (line in Coconut source)

                return Composite(  #427 (line in Coconut source)
                    needs,  #428 (line in Coconut source)
                    lambda resolve: _coconut_partial(maybe,  #429 (line in Coconut source)
                        _Binary.nullField(tp.oid(resolve)),  #430 (line in Coconut source)
                        _coconut_base_compose(encoder(resolve), (_coconut_partial(_Binary.field, tp.oid(resolve)), 0, False))),  #431 (line in Coconut source)
                    lambda x: [maybe("NULL", shown, x),])  #433 (line in Coconut source)



        if not _coconut_match_check_2:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def field[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #416 (line in Coconut source)




_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #437 (line in Coconut source)

def composite(schema: Maybe[str], name: str, fields: Composite[_coconut_typevar_A_14]) -> Value[_coconut_typevar_A_14]:  #437 (line in Coconut source)
    """
    composite :: Maybe Text -> Text -> Composite a -> Value a
    -- a type made with "create type ... as (...)", or a table's rows
    """  #441 (line in Coconut source)
    _coconut_where_tp_2 = Typed(schema, name, None)  #448 (line in Coconut source)


    return Value(  #442 (line in Coconut source)
        _coconut_where_tp_2,  #443 (line in Coconut source)
        (*fields.needs, *_coconut_where_tp_2.needs),  #444 (line in Coconut source)
        lambda resolve: _coconut_base_compose(fields.encoder(resolve), (_Binary.composite, 0, False)),  #445 (line in Coconut source)
        lambda x: f"ROW ({', '.join(fields.shown(x))})")  #446 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(composite)  #437 (line in Coconut source)


__all__ = [  #451 (line in Coconut source)
    "array",  #452 (line in Coconut source)
    "Array",  #453 (line in Coconut source)
    "bool",  #454 (line in Coconut source)
    "bpchar",  #455 (line in Coconut source)
    "bytea",  #456 (line in Coconut source)
    "char",  #457 (line in Coconut source)
    "citext",  #458 (line in Coconut source)
    "composite",  #459 (line in Coconut source)
    "Composite",  #460 (line in Coconut source)
    "custom",  #461 (line in Coconut source)
    "date",  #462 (line in Coconut source)
    "datemultirange",  #463 (line in Coconut source)
    "daterange",  #464 (line in Coconut source)
    "dimension",  #465 (line in Coconut source)
    "element",  #466 (line in Coconut source)
    "enum",  #467 (line in Coconut source)
    "field",  #468 (line in Coconut source)
    "float4",  #469 (line in Coconut source)
    "float8",  #470 (line in Coconut source)
    "foldableArray",  #471 (line in Coconut source)
    "hstore",  #472 (line in Coconut source)
    "inet",  #473 (line in Coconut source)
    "int2",  #474 (line in Coconut source)
    "int4",  #475 (line in Coconut source)
    "int4multirange",  #476 (line in Coconut source)
    "int4range",  #477 (line in Coconut source)
    "int8",  #478 (line in Coconut source)
    "int8multirange",  #479 (line in Coconut source)
    "int8range",  #480 (line in Coconut source)
    "interval",  #481 (line in Coconut source)
    "json",  #482 (line in Coconut source)
    "jsonb",  #483 (line in Coconut source)
    "jsonbBytes",  #484 (line in Coconut source)
    "jsonbLazyBytes",  #485 (line in Coconut source)
    "jsonBytes",  #486 (line in Coconut source)
    "jsonLazyBytes",  #487 (line in Coconut source)
    "macaddr",  #488 (line in Coconut source)
    "nonNullable",  #489 (line in Coconut source)
    "noParams",  #490 (line in Coconut source)
    "nullable",  #491 (line in Coconut source)
    "numeric",  #492 (line in Coconut source)
    "nummultirange",  #493 (line in Coconut source)
    "numrange",  #494 (line in Coconut source)
    "param",  #495 (line in Coconut source)
    "Params",  #496 (line in Coconut source)
    "text",  #497 (line in Coconut source)
    "time",  #498 (line in Coconut source)
    "timestamp",  #499 (line in Coconut source)
    "timestamptz",  #500 (line in Coconut source)
    "timetz",  #501 (line in Coconut source)
    "tsmultirange",  #502 (line in Coconut source)
    "tsrange",  #503 (line in Coconut source)
    "tstzmultirange",  #504 (line in Coconut source)
    "tstzrange",  #505 (line in Coconut source)
    "unknown",  #506 (line in Coconut source)
    "uuid",  #507 (line in Coconut source)
    "Value",  #508 (line in Coconut source)
    "varchar"]  #509 (line in Coconut source)
