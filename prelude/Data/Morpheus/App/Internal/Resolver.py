#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f7d82de

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Morpheus/App/Internal/Resolver.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.App.Internal.Resolver: Resolver, the monad that fields' values
are found in. It knows which part of the request it's answering, reports all of
the errors of fields that don't depend on each other, and runs actions of
another monad with lift.

A Resolver is a program of instructions, which `_run` goes through with a stack
of frames, each with what to do with the result of the instruction before it.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import Polymorphic  #13 (line in Coconut source)
from prelude.base.classes import Pure  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import liftIO  #13 (line in Coconut source)
from prelude.base.classes import mappend  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Bifunctor import second  #17 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInterface  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataObject  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Arguments  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Field  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Null  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Operation  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Value  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import render  #18 (line in Coconut source)
import prelude.Data.Morpheus.Internal.AST as _AST  #22 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import asError  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import at  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import internal  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import isInternal  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Config  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLResponse  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import renderResponse  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Failure  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Result  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import resultOr  #33 (line in Coconut source)


#: type O = the type of operation, which is one of these, for the types:


class QUERY():  #45 (line in Coconut source)
    """What only looks things up."""  #46 (line in Coconut source)


class MUTATION():  #49 (line in Coconut source)
    """What changes things, and can `publish` events that say so."""  #50 (line in Coconut source)


class SUBSCRIPTION():  #53 (line in Coconut source)
    """What's sent again for each event."""  #54 (line in Coconut source)


class ResolverContext(_coconut.NamedTuple("ResolverContext", [("currentSelection", 'Field'), ("schema", 'Schema'), ("operation", 'Operation'), ("config", 'Config'), ("currentType", 'TypeDefinition'), ("event", 'T.Any'), ("namedResolvers", 'T.Mapping[str, T.Any]')])):  #57 (line in Coconut source)
    """
    data ResolverContext = ResolverContext
      { currentSelection :: Selection VALID, schema :: Schema VALID,
        operation :: Operation VALID, config :: Config,
        currentType :: TypeDefinition ANY VALID }
    -- and the event that a subscription is being answered for, and the
    --  resolvers that refs go to
    """  #73 (line in Coconut source)


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('currentSelection', 'schema', 'operation', 'config', 'currentType', 'event', 'namedResolvers')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        currentSelection: Field  #57 (line in Coconut source)
        schema: Schema  #57 (line in Coconut source)
        operation: Operation  #57 (line in Coconut source)
        config: Config  #57 (line in Coconut source)
        currentType: TypeDefinition  #57 (line in Coconut source)
        event: T.Any  #57 (line in Coconut source)
        namedResolvers: T.Mapping[str, T.Any]  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (currentSelection, schema, operation, config, currentType, event, namedResolvers,) = _coconut.data_field_getters(7)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    def __new__(cls,  #57 (line in Coconut source)
        currentSelection: Field,  #58 (line in Coconut source)
        schema: Schema,  #59 (line in Coconut source)
        operation: Operation,  #60 (line in Coconut source)
        config: Config,  #61 (line in Coconut source)
        currentType: TypeDefinition,  #62 (line in Coconut source)
        event: T.Any=None,  #63 (line in Coconut source)
        namedResolvers: T.Mapping[str, T.Any]=frozendict()):  #64 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (currentSelection, schema, operation, config, currentType, event, namedResolvers))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0], 6: __new__.__defaults__[1]}  #57 (line in Coconut source)
        _field_defaults = {"event": __new__.__defaults__[0], "namedResolvers": __new__.__defaults__[1]}  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('currentSelection', 'schema', 'operation', 'config', 'currentType', 'event', 'namedResolvers'))  #57 (line in Coconut source)

class _Log(_coconut.NamedTuple("_Log", [("events", '_coconut.typing.Sequence[T.Any]'), ("warnings", '_coconut.typing.Sequence[GQLError]'), ("cache", 'T.Mapping[T.Any, T.Any]')])):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('events', 'warnings', 'cache')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        events: _coconut.typing.Sequence[T.Any]  #76 (line in Coconut source)
        warnings: _coconut.typing.Sequence[GQLError]  #76 (line in Coconut source)
        cache: T.Mapping[T.Any, T.Any]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (events, warnings, cache,) = _coconut.data_field_getters(3)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    def __new__(cls,  #76 (line in Coconut source)
        events: _coconut.typing.Sequence[T.Any]=(),  #77 (line in Coconut source)
        warnings: _coconut.typing.Sequence[GQLError]=(),  #78 (line in Coconut source)
        cache: T.Mapping[T.Any, T.Any]=frozendict()):  #79 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (events, warnings, cache))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #76 (line in Coconut source)
        _field_defaults = {"events": __new__.__defaults__[0], "warnings": __new__.__defaults__[1], "cache": __new__.__defaults__[2]}  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('events', 'warnings', 'cache'))  #76 (line in Coconut source)


_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #111 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Resolver: 'Resolver[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #83 (line in Coconut source)
class _coconut_union_Resolver(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #83 (line in Coconut source)
    """
    data Resolver (o :: OperationType) event m value
    -- a Monad, MonadTrans, MonadIO, MonadFail, MonadError GQLError, and
    --  MonadReader ResolverContext. Write one as an async function with @do,
    --  with the values that fields need from getArgument and lift.
    """  #89 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Resolver[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #83 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Resolver[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        _coconut_union_variants = ('_Return', '_Throw', '_Ask', '_Bind', '_All', '_Catch', '_Local', '_Lift', '_Note')  #83 (line in Coconut source)

    @staticmethod  #101 (line in Coconut source)
    def __pure__(x: T.Any) -> Resolver:  #102 (line in Coconut source)
        return _Return(x)  #102 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
        return _Bind(  #104 (line in Coconut source)
            self, _coconut_base_compose(func, (_Return, 0, False)))  #105 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]], other: T.Any) -> Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Return(f(x))) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #109 (line in Coconut source)
        else:  #109 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut.unmatched  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #109 (line in Coconut source)
                    f = _coconut.unmatched  #109 (line in Coconut source)
                    x = _coconut.unmatched  #109 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #109 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #109 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #109 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0[0]  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #109 (line in Coconut source)
                if _coconut_match_kwargs:  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                f = _coconut_match_set_name_f  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                return _Return(f(x))  #109 (line in Coconut source)

        return _Bind(_All([self, other]), (((lambda _coconut_lambda_arg_0: ([(_Return(f(x))) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #109 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_1]]) -> Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
        return _Bind(self, func)  #112 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def __fail__(msg: str) -> Resolver:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_throw)(msg)  #115 (line in Coconut source)


    @staticmethod  #117 (line in Coconut source)
    def __lift__(m: T.Any) -> Resolver:  #118 (line in Coconut source)
        return _Lift(m)  #118 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Resolver:  #121 (line in Coconut source)
        return _Lift(liftIO(io))  #121 (line in Coconut source)


    @staticmethod  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def __throwError__(err: _coconut.typing.Union[GQLError, str]) -> Resolver:  #124 (line in Coconut source)
        return _coconut_tail_call_of(_throw)(err)  #124 (line in Coconut source)


    def __catchError__(self: _coconut.typing.Union[_Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]], handler: _coconut.typing.Callable[[GQLError], T.Any]) -> Resolver:  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
        return _Catch(self, handler)  #129 (line in Coconut source)


    @staticmethod  #131 (line in Coconut source)
    def __reader__(func: _coconut.typing.Callable[[ResolverContext], T.Any]) -> Resolver:  #132 (line in Coconut source)
        return _Ask(func)  #132 (line in Coconut source)


    def __local__(self: _coconut.typing.Union[_Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[ResolverContext], ResolverContext]) -> Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
        return _Local(func, self)  #138 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[_Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]], other: T.Any) -> Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_Return(mappend(x, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #141 (line in Coconut source)
        else:  #141 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #141 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #141 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #141 (line in Coconut source)
                    x = _coconut.unmatched  #141 (line in Coconut source)
                    y = _coconut.unmatched  #141 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #141 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #141 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #141 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #141 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #141 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #141 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1[1]  #141 (line in Coconut source)
                if _coconut_match_kwargs:  #141 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
                x = _coconut_match_set_name_x  #141 (line in Coconut source)
                y = _coconut_match_set_name_y  #141 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #141 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
                return _Return(mappend(x, y))  #141 (line in Coconut source)

        return _Bind(_All([self, other]), (((lambda _coconut_lambda_arg_0: ([(_Return(mappend(x, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #141 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #143 (line in Coconut source)
        return "<Resolver>"  #143 (line in Coconut source)


    #: type ResolverState = ResolverStateT () Identity
    #: -- a Resolver that doesn't run any other monad's actions

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Resolver = _coconut.class_named(_coconut_py_str('Resolver'))(_coconut_union_Resolver)  #83 (line in Coconut source)
if TYPE_CHECKING:  #90 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #90 (line in Coconut source)
        __match_args__ = ('x',)  #90 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Return[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
        @_coconut.property  #90 (line in Coconut source)
        def x(self) -> 'T.Any':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.NamedTuple("_Return", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #90 (line in Coconut source)
        __slots__ = ()  #90 (line in Coconut source)
class _Return(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('x',)  #90 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #90 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #90 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        x: T.Any  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #90 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #90 (line in Coconut source)
        __iter_getitem__ = None  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #90 (line in Coconut source)
if TYPE_CHECKING:  #91 (line in Coconut source)
    class _coconut_data_fields__Throw(_coconut.typing.Tuple['_coconut.typing.Sequence[GQLError]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #91 (line in Coconut source)
        __match_args__ = ('errors',)  #91 (line in Coconut source)
        def __new__(cls, errors: '_coconut.typing.Sequence[GQLError]') -> '_Throw[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #91 (line in Coconut source)
            raise _coconut.NotImplementedError()  #91 (line in Coconut source)
        @_coconut.property  #91 (line in Coconut source)
        def errors(self) -> '_coconut.typing.Sequence[GQLError]':  #91 (line in Coconut source)
            raise _coconut.NotImplementedError()  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    class _coconut_data_fields__Throw(_coconut.NamedTuple("_Throw", [("errors", '_coconut.typing.Sequence[GQLError]')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #91 (line in Coconut source)
        __slots__ = ()  #91 (line in Coconut source)
class _Throw(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('errors',)  #91 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        errors: _coconut.typing.Sequence[GQLError]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errors,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #91 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #91 (line in Coconut source)
        __iter_getitem__ = None  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errors',))  #91 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    class _coconut_data_fields__Ask(_coconut.typing.Tuple['_coconut.typing.Callable[[ResolverContext], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #92 (line in Coconut source)
        __match_args__ = ('func',)  #92 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[ResolverContext], T.Any]') -> '_Ask[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[ResolverContext], T.Any]':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    class _coconut_data_fields__Ask(_coconut.NamedTuple("_Ask", [("func", '_coconut.typing.Callable[[ResolverContext], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #92 (line in Coconut source)
        __slots__ = ()  #92 (line in Coconut source)
class _Ask(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('func',)  #92 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        func: _coconut.typing.Callable[[ResolverContext], T.Any]  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #92 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #92 (line in Coconut source)
        __iter_getitem__ = None  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #92 (line in Coconut source)
if TYPE_CHECKING:  #93 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #93 (line in Coconut source)
        __match_args__ = ('m', 'func')  #93 (line in Coconut source)
        def __new__(cls, m: 'T.Any', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
        @_coconut.property  #93 (line in Coconut source)
        def m(self) -> 'T.Any':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
        @_coconut.property  #93 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.NamedTuple("_Bind", [("m", 'T.Any'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #93 (line in Coconut source)
        __slots__ = ()  #93 (line in Coconut source)
class _Bind(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('m', 'func')  #93 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #93 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #93 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        m: T.Any  #93 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #93 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #93 (line in Coconut source)
        __iter_getitem__ = None  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'func'))  #93 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    class _coconut_data_fields__All(_coconut.typing.Tuple['_coconut.typing.Sequence[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #94 (line in Coconut source)
        __match_args__ = ('ms',)  #94 (line in Coconut source)
        def __new__(cls, ms: '_coconut.typing.Sequence[T.Any]') -> '_All[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def ms(self) -> '_coconut.typing.Sequence[T.Any]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    class _coconut_data_fields__All(_coconut.NamedTuple("_All", [("ms", '_coconut.typing.Sequence[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #94 (line in Coconut source)
        __slots__ = ()  #94 (line in Coconut source)
class _All(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('ms',)  #94 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #94 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #94 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        ms: _coconut.typing.Sequence[T.Any]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ms,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #94 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #94 (line in Coconut source)
        __iter_getitem__ = None  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ms',))  #94 (line in Coconut source)
if TYPE_CHECKING:  #95 (line in Coconut source)
    class _coconut_data_fields__Catch(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[GQLError], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #95 (line in Coconut source)
        __match_args__ = ('m', 'handler')  #95 (line in Coconut source)
        def __new__(cls, m: 'T.Any', handler: '_coconut.typing.Callable[[GQLError], T.Any]') -> '_Catch[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def m(self) -> 'T.Any':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[GQLError], T.Any]':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    class _coconut_data_fields__Catch(_coconut.NamedTuple("_Catch", [("m", 'T.Any'), ("handler", '_coconut.typing.Callable[[GQLError], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #95 (line in Coconut source)
        __slots__ = ()  #95 (line in Coconut source)
class _Catch(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('m', 'handler')  #95 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        m: T.Any  #95 (line in Coconut source)
        handler: _coconut.typing.Callable[[GQLError], T.Any]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, handler,) = _coconut.data_field_getters(2)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #95 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #95 (line in Coconut source)
        __iter_getitem__ = None  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'handler'))  #95 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields__Local(_coconut.typing.Tuple['_coconut.typing.Callable[[ResolverContext], ResolverContext]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #96 (line in Coconut source)
        __match_args__ = ('func', 'm')  #96 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[ResolverContext], ResolverContext]', m: 'T.Any') -> '_Local[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[ResolverContext], ResolverContext]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def m(self) -> 'T.Any':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields__Local(_coconut.NamedTuple("_Local", [("func", '_coconut.typing.Callable[[ResolverContext], ResolverContext]'), ("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class _Local(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('func', 'm')  #96 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #96 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #96 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        func: _coconut.typing.Callable[[ResolverContext], ResolverContext]  #96 (line in Coconut source)
        m: T.Any  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, m,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #96 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #96 (line in Coconut source)
        __iter_getitem__ = None  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'm'))  #96 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #97 (line in Coconut source)
        __match_args__ = ('action',)  #97 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> '_Lift[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def action(self) -> 'T.Any':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.NamedTuple("_Lift", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class _Lift(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('action',)  #97 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        action: T.Any  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #97 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #97 (line in Coconut source)
        __iter_getitem__ = None  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #97 (line in Coconut source)
if TYPE_CHECKING:  #98 (line in Coconut source)
    class _coconut_data_fields__Note(_coconut.typing.Tuple['_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[T.Any, _Log])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #98 (line in Coconut source)
        __match_args__ = ('func',)  #98 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[T.Any, _Log])]') -> '_Note[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
        @_coconut.property  #98 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[T.Any, _Log])]':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    class _coconut_data_fields__Note(_coconut.NamedTuple("_Note", [("func", '_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[T.Any, _Log])]')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #98 (line in Coconut source)
        __slots__ = ()  #98 (line in Coconut source)
class _Note(_coconut_union_Resolver[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut_data_fields__Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('func',)  #98 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        func: _coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[T.Any, _Log])]  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #98 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #98 (line in Coconut source)
        __iter_getitem__ = None  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #98 (line in Coconut source)

if TYPE_CHECKING:  #83 (line in Coconut source)
    Resolver: _coconut.typing.TypeAlias = _coconut.typing.Union[_Return[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Throw[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Ask[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _All[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Catch[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Local[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], _Note[_coconut_typevar_O_0, _coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]]  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    _coconut_union_Resolver.__union_variants__ = (_Return, _Throw, _Ask, _Bind, _All, _Catch, _Local, _Lift, _Note)  #83 (line in Coconut source)
    _coconut_union_Resolver.__union__ = _coconut_union_Resolver  #83 (line in Coconut source)
    Resolver = _coconut_union_Resolver  #83 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #148 (line in Coconut source)
if TYPE_CHECKING:  #148 (line in Coconut source)
    ResolverState = _coconut.TypeAliasType("ResolverState", 'Resolver[T.Any, T.Any, T.Any, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    ResolverState = _coconut_type_alias('ResolverState', 'Resolver[T.Any, T.Any, T.Any, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #148 (line in Coconut source)



_null: Resolver = _Return(None)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


def asResolver(m: T.Any) -> T.Any:  #154 (line in Coconut source)
    """Resolves placeholders, such as pure(x) and lift(m), to a Resolver."""  #155 (line in Coconut source)
    found = (asTypeOf)(m, _null)  #156 (line in Coconut source)
    if (_coconut.isinstance)(found, Resolver):  #157 (line in Coconut source)
        return found  #158 (line in Coconut source)
    raise TypeError(  #159 (line in Coconut source)
        f"expected a Resolver, but got {found!r} (an action of the monad inside it needs lift or "  #160 (line in Coconut source)
        + "liftIO, and a plain value needs pure)")  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asResolver)  #154 (line in Coconut source)


def isResolver(x: T.Any) -> bool:  #165 (line in Coconut source)
    return (isinstance)(x, (Resolver, Polymorphic))  #165 (line in Coconut source)


# Running them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isResolver)  #165 (line in Coconut source)


class _Then(_coconut.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("ctx", 'ResolverContext')])):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('func', 'ctx')  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #171 (line in Coconut source)
        ctx: ResolverContext  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, ctx,) = _coconut.data_field_getters(2)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'ctx'))  #171 (line in Coconut source)


class _Next(_coconut.NamedTuple("_Next", [("left", '_coconut.typing.Sequence[T.Any]'), ("index", 'int'), ("done", 'T.Any'), ("errors", '_coconut.typing.Sequence[GQLError]'), ("ctx", 'ResolverContext')])):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('left', 'index', 'done', 'errors', 'ctx')  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        left: _coconut.typing.Sequence[T.Any]  #174 (line in Coconut source)
        index: int  #174 (line in Coconut source)
        done: T.Any  #174 (line in Coconut source)
        errors: _coconut.typing.Sequence[GQLError]  #174 (line in Coconut source)
        ctx: ResolverContext  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, index, done, errors, ctx,) = _coconut.data_field_getters(5)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'index', 'done', 'errors', 'ctx'))  #174 (line in Coconut source)


class _Handle(_coconut.NamedTuple("_Handle", [("handler", '_coconut.typing.Callable[[GQLError], T.Any]'), ("ctx", 'ResolverContext'), ("log", '_Log')])):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('handler', 'ctx', 'log')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        handler: _coconut.typing.Callable[[GQLError], T.Any]  #183 (line in Coconut source)
        ctx: ResolverContext  #183 (line in Coconut source)
        log: _Log  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler, ctx, log,) = _coconut.data_field_getters(3)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler', 'ctx', 'log'))  #183 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    _Frames = _coconut.TypeAliasType("_Frames", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    _Frames = _coconut_type_alias('_Frames', 'T.Tuple[T.Any, ...]', _coconut.globals())  #186 (line in Coconut source)



def _unlinked(xs: T.Any) -> _coconut.typing.Sequence[T.Any]:  #189 (line in Coconut source)
    """What was added to a linked list, oldest first."""  #190 (line in Coconut source)
    return list(unfold(lambda link: (link[0], link[1]) if link else None, xs))[::-1]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _run(m: Resolver, ctx: ResolverContext, frames: _Frames, log: _Log) -> T.Any:  #194 (line in Coconut source)
    """Runs it, to an action of the other monad that gives a Result, and the log."""  #195 (line in Coconut source)
    while True:  #194 (line in Coconut source)
        _coconut_case_match_to_0 = m  #195 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #197 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #197 (line in Coconut source)
            x = _coconut.unmatched  #197 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #197 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #197 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #197 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #197 (line in Coconut source)
                _coconut_case_match_check_0 = True  #197 (line in Coconut source)
        if _coconut_case_match_check_0:  #197 (line in Coconut source)
            x = _coconut_match_set_name_x  #197 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #197 (line in Coconut source)
            return _coconut_tail_call_of(_succeed)(x, frames, log)  #198 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #199 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #199 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #199 (line in Coconut source)
                inner = _coconut.unmatched  #199 (line in Coconut source)
                func = _coconut.unmatched  #199 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #199 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #199 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #199 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_3[0]  #199 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3[1]  #199 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #199 (line in Coconut source)
            if _coconut_case_match_check_0:  #199 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #199 (line in Coconut source)
                func = _coconut_match_set_name_func  #199 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
                try:  #200 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #200 (line in Coconut source)
                except _coconut.NameError:  #200 (line in Coconut source)
                    _coconut_tre_check_0 = False  #200 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #200 (line in Coconut source)
                    (m, ctx, frames, log,) = (asResolver(inner), ctx, (_Then(func, ctx), frames), log,)  #200 (line in Coconut source)
                    continue  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asResolver(inner), ctx, (_Then(func, ctx), frames), log)  #200 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #201 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #201 (line in Coconut source)
                func = _coconut.unmatched  #201 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Ask):  #201 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Ask, '_Ask', 1)  #201 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #201 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_4[0]  #201 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_case_match_check_0:  #201 (line in Coconut source)
                func = _coconut_match_set_name_func  #201 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #201 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(func(ctx), frames, log)  #202 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #203 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut.unmatched  #203 (line in Coconut source)
                ms = _coconut.unmatched  #203 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _All):  #203 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _All, '_All', 1)  #203 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #203 (line in Coconut source)
                    _coconut_match_set_name_ms = _coconut_match_temp_5[0]  #203 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_case_match_check_0:  #203 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #203 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #203 (line in Coconut source)
                return _coconut_tail_call_of(_next)(_Next(ms, 0, (), (), ctx), frames, log)  #204 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #205 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #205 (line in Coconut source)
                action = _coconut.unmatched  #205 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lift):  #205 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lift, '_Lift', 1)  #205 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #205 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_6[0]  #205 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_case_match_check_0:  #205 (line in Coconut source)
                action = _coconut_match_set_name_action  #205 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #205 (line in Coconut source)
                return _coconut_tail_call_of(_lifted)(action, frames, log)  #206 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #207 (line in Coconut source)
                _coconut_match_set_name_change = _coconut.unmatched  #207 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #207 (line in Coconut source)
                change = _coconut.unmatched  #207 (line in Coconut source)
                inner = _coconut.unmatched  #207 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Local):  #207 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Local, '_Local', 2)  #207 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #207 (line in Coconut source)
                    _coconut_match_set_name_change = _coconut_match_temp_7[0]  #207 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_7[1]  #207 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_case_match_check_0:  #207 (line in Coconut source)
                change = _coconut_match_set_name_change  #207 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #207 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #207 (line in Coconut source)
                try:  #208 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #208 (line in Coconut source)
                except _coconut.NameError:  #208 (line in Coconut source)
                    _coconut_tre_check_0 = False  #208 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #208 (line in Coconut source)
                    (m, ctx, frames, log,) = (asResolver(inner), change(ctx), frames, log,)  #208 (line in Coconut source)
                    continue  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asResolver(inner), change(ctx), frames, log)  #208 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #209 (line in Coconut source)
                _coconut_match_set_name_change = _coconut.unmatched  #209 (line in Coconut source)
                change = _coconut.unmatched  #209 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Note):  #209 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Note, '_Note', 1)  #209 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #209 (line in Coconut source)
                    _coconut_match_set_name_change = _coconut_match_temp_8[0]  #209 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_case_match_check_0:  #209 (line in Coconut source)
                change = _coconut_match_set_name_change  #209 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #209 (line in Coconut source)
                value, changed = change(log)  #210 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(value, frames, changed)  #211 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #212 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut.unmatched  #212 (line in Coconut source)
                errors = _coconut.unmatched  #212 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Throw):  #212 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _Throw, '_Throw', 1)  #212 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #212 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_9[0]  #212 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_case_match_check_0:  #212 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #212 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #212 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(errors, frames, log)  #213 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #214 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #214 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut.unmatched  #214 (line in Coconut source)
                inner = _coconut.unmatched  #214 (line in Coconut source)
                handler = _coconut.unmatched  #214 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Catch):  #214 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_0, _Catch, '_Catch', 2)  #214 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #214 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_10[0]  #214 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_10[1]  #214 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_case_match_check_0:  #214 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #214 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #214 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #214 (line in Coconut source)
                try:  #215 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #215 (line in Coconut source)
                except _coconut.NameError:  #215 (line in Coconut source)
                    _coconut_tre_check_0 = False  #215 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #215 (line in Coconut source)
                    (m, ctx, frames, log,) = (  #215 (line in Coconut source)
                        asResolver(inner), ctx, (_Handle(handler, ctx, log), frames), log,)  #216 (line in Coconut source)
                    continue  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(  #215 (line in Coconut source)
                        asResolver(inner), ctx, (_Handle(handler, ctx, log), frames), log)  #216 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Return) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Ask) or _coconut.isinstance(_coconut_case_match_to_0, _All) or _coconut.isinstance(_coconut_case_match_to_0, _Lift) or _coconut.isinstance(_coconut_case_match_to_0, _Local) or _coconut.isinstance(_coconut_case_match_to_0, _Note) or _coconut.isinstance(_coconut_case_match_to_0, _Throw) or _coconut.isinstance(_coconut_case_match_to_0, _Catch):  #196 (line in Coconut source)
                    _coconut.match_already_handled()  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #196 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #196 (line in Coconut source)
                assert not _coconut.isinstance(m, (_Return, _Bind, _Ask, _All, _Lift, _Local, _Note, _Throw, _Catch))  #196 (line in Coconut source)
        return None  #194 (line in Coconut source)
_coconut_recursive_func_0 = _run  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #194 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _lifted(action: T.Any, frames: _Frames, log: _Log) -> T.Any:  #220 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        if _coconut.isinstance(action, Pure):  #222 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(action))[0]  #222 (line in Coconut source)
            return _succeed(_coconut_case_x_0, frames, log)  #222 (line in Coconut source)
        return (bind)(action, (lambda x: _succeed(x, frames, log)))  #223 (line in Coconut source)


else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('0 action, frames, log', {"action": 'T.Any', "frames": '_Frames', "log": '_Log', "return": 'T.Any'})  #220 (line in Coconut source)
    def _lifted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #220 (line in Coconut source)
        if not _coconut_match_check_0:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("frames" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("log" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("frames")  #222 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("log")  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #222 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_temp_12  #222 (line in Coconut source)
                    _coconut_match_set_name_log = _coconut_match_temp_13  #222 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_0 = True  #222 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #222 (line in Coconut source)
                        _coconut_match_check_0 = None  #222 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Pure, 'Pure', 1, ())  #222 (line in Coconut source)
            if _coconut_match_check_0:  #222 (line in Coconut source)
                x = _coconut_match_set_name_x  #222 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #222 (line in Coconut source)
                log = _coconut_match_set_name_log  #222 (line in Coconut source)

                return _coconut_tail_call_of(_succeed)(x, frames, log)  #222 (line in Coconut source)

        if not _coconut_match_check_0:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("frames" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("log" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("action")  #223 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("frames")  #223 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("log")  #223 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_15  #223 (line in Coconut source)
                _coconut_match_set_name_frames = _coconut_match_temp_16  #223 (line in Coconut source)
                _coconut_match_set_name_log = _coconut_match_temp_17  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_0 = True  #223 (line in Coconut source)
            if _coconut_match_check_0:  #223 (line in Coconut source)
                action = _coconut_match_set_name_action  #223 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #223 (line in Coconut source)
                log = _coconut_match_set_name_log  #223 (line in Coconut source)

                return _coconut_tail_call_of((bind))(action, (lambda x: _succeed(x, frames, log)))  #223 (line in Coconut source)



        if not _coconut_match_check_0:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lifted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #220 (line in Coconut source)




@_coconut_tco  #226 (line in Coconut source)
def _next(frame: _Next, frames: _Frames, log: _Log) -> T.Any:  #226 (line in Coconut source)
    """The next one of several, or all of their results."""  #227 (line in Coconut source)
    if frame.index < len(frame.left):  #228 (line in Coconut source)
        return _coconut_tail_call_of(_run)(asResolver(frame.left[frame.index]), frame.ctx, (frame, frames), log)  #229 (line in Coconut source)
    if frame.errors:  #230 (line in Coconut source)
        return _coconut_tail_call_of(_fail)(frame.errors, frames, log)  #231 (line in Coconut source)
    return _coconut_tail_call_of(_succeed)(_unlinked(frame.done), frames, log)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #226 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _succeed(x: T.Any, frames: _Frames, log: _Log) -> T.Any:  #235 (line in Coconut source)
    while True:  #235 (line in Coconut source)
        if not frames:  #236 (line in Coconut source)
            return _coconut_tail_call_of(pure)((Success(x, log.warnings), log))  #237 (line in Coconut source)
        frame, rest = frames  #238 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #239 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #240 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #240 (line in Coconut source)
            _coconut_match_set_name_ctx = _coconut.unmatched  #240 (line in Coconut source)
            func = _coconut.unmatched  #240 (line in Coconut source)
            ctx = _coconut.unmatched  #240 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Then):  #240 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Then and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Then, '_Then', 2)  #240 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #240 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18[0]  #240 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_temp_18[1]  #240 (line in Coconut source)
                _coconut_case_match_check_1 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_1:  #240 (line in Coconut source)
            func = _coconut_match_set_name_func  #240 (line in Coconut source)
            ctx = _coconut_match_set_name_ctx  #240 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #240 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asResolver(func(x)), ctx, rest, log)  #241 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #242 (line in Coconut source)
                assert not _coconut.isinstance(frame, _Then)  #242 (line in Coconut source)
                _coconut_match_set_name_index = _coconut.unmatched  #242 (line in Coconut source)
                _coconut_match_set_name_done = _coconut.unmatched  #242 (line in Coconut source)
                index = _coconut.unmatched  #242 (line in Coconut source)
                done = _coconut.unmatched  #242 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Next):  #242 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Next and _coconut.len(_coconut_case_match_to_1) == 5 else _coconut_match_data_fields(_coconut_case_match_to_1, _Next, '_Next', 5)  #242 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #242 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_19[1]  #242 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_19[2]  #242 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #242 (line in Coconut source)
            if _coconut_case_match_check_1:  #242 (line in Coconut source)
                index = _coconut_match_set_name_index  #242 (line in Coconut source)
                done = _coconut_match_set_name_done  #242 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #242 (line in Coconut source)
                if TYPE_CHECKING:  #242 (line in Coconut source)
                    assert _coconut.isinstance(frame, _Next)  #242 (line in Coconut source)
                return _coconut_tail_call_of(_next)(frame._replace(index=index + 1, done=(x, done)), rest, log)  #243 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #244 (line in Coconut source)
            try:  #245 (line in Coconut source)
                _coconut_tre_check_0 = _succeed is _coconut_recursive_func_1  #245 (line in Coconut source)
            except _coconut.NameError:  #245 (line in Coconut source)
                _coconut_tre_check_0 = False  #245 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #245 (line in Coconut source)
                (x, frames, log,) = (x, rest, log,)  #245 (line in Coconut source)
                continue  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, rest, log)  #245 (line in Coconut source)

        return None  #235 (line in Coconut source)

_coconut_recursive_func_1 = _succeed  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #235 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _fail(errors: _coconut.typing.Sequence[GQLError], frames: _Frames, log: _Log) -> T.Any:  #248 (line in Coconut source)
    while True:  #248 (line in Coconut source)
        if not frames:  #249 (line in Coconut source)
            return _coconut_tail_call_of(pure)((Failure([*errors, *log.warnings]), log))  #250 (line in Coconut source)
        frame, rest = frames  #251 (line in Coconut source)
        _coconut_case_match_to_2 = frame  #252 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #253 (line in Coconut source)
            _coconut_match_set_name_index = _coconut.unmatched  #253 (line in Coconut source)
            _coconut_match_set_name_others = _coconut.unmatched  #253 (line in Coconut source)
            index = _coconut.unmatched  #253 (line in Coconut source)
            others = _coconut.unmatched  #253 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Next):  #253 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Next and _coconut.len(_coconut_case_match_to_2) == 5 else _coconut_match_data_fields(_coconut_case_match_to_2, _Next, '_Next', 5)  #253 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #253 (line in Coconut source)
                _coconut_match_set_name_index = _coconut_match_temp_20[1]  #253 (line in Coconut source)
                _coconut_match_set_name_others = _coconut_match_temp_20[3]  #253 (line in Coconut source)
                _coconut_case_match_check_2 = True  #253 (line in Coconut source)
        if _coconut_case_match_check_2:  #253 (line in Coconut source)
            index = _coconut_match_set_name_index  #253 (line in Coconut source)
            others = _coconut_match_set_name_others  #253 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                assert _coconut.isinstance(frame, _Next)  #253 (line in Coconut source)
            return _coconut_tail_call_of(_next)(  #254 (line in Coconut source)
                frame._replace(index=index + 1, errors=[*others, *errors]), rest, log)  #255 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #257 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut.unmatched  #257 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut.unmatched  #257 (line in Coconut source)
                _coconut_match_set_name_before = _coconut.unmatched  #257 (line in Coconut source)
                handler = _coconut.unmatched  #257 (line in Coconut source)
                ctx = _coconut.unmatched  #257 (line in Coconut source)
                before = _coconut.unmatched  #257 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Handle):  #257 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Handle and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _Handle, '_Handle', 3)  #257 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #257 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_21[0]  #257 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_21[1]  #257 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_21[2]  #257 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #257 (line in Coconut source)
            if _coconut_case_match_check_2:  #257 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #257 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #257 (line in Coconut source)
                before = _coconut_match_set_name_before  #257 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #257 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asResolver(handler(errors[0])), ctx, rest, before)  #258 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #259 (line in Coconut source)
            try:  #260 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_2  #260 (line in Coconut source)
            except _coconut.NameError:  #260 (line in Coconut source)
                _coconut_tre_check_0 = False  #260 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #260 (line in Coconut source)
                (errors, frames, log,) = (errors, rest, log,)  #260 (line in Coconut source)
                continue  #260 (line in Coconut source)
            else:  #260 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(errors, rest, log)  #260 (line in Coconut source)

        return None  #248 (line in Coconut source)

_coconut_recursive_func_2 = _fail  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #248 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def runResolverT(m: T.Any, ctx: ResolverContext) -> T.Any:  #263 (line in Coconut source)
    """
    runResolverStateM :: ResolverStateT e m a -> ResolverContext -> m (Result GQLError ([e], a))
    """  #266 (line in Coconut source)
    if TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(found.__fmap__(lambda x: (log.events, x))) for [found, log] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #268 (line in Coconut source)
    else:  #267 (line in Coconut source)
        @_coconut_tco  #267 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #267 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #267 (line in Coconut source)
                _coconut_match_set_name_log = _coconut.unmatched  #267 (line in Coconut source)
                found = _coconut.unmatched  #268 (line in Coconut source)
                log = _coconut.unmatched  #268 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, log))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[0]  #267 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2)):  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, log))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_22[0]  #267 (line in Coconut source)
            _coconut_match_set_name_log = _coconut_match_temp_22[1]  #267 (line in Coconut source)
            if _coconut_match_kwargs:  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, log))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            found = _coconut_match_set_name_found  #267 (line in Coconut source)
            log = _coconut_match_set_name_log  #267 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #267 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((found, log))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
            return _coconut_tail_call_of(found.__fmap__)(lambda x: (log.events, x))  #268 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(  #267 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(found.__fmap__(lambda x: (log.events, x))) for [found, log] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #268 (line in Coconut source)
        _run(asResolver(m), ctx, (), _Log()))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResolverT)  #263 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #273 (line in Coconut source)

def runResolverState(m: ResolverState[_coconut_typevar_A_2], ctx: ResolverContext) -> GQLResult[_coconut_typevar_A_2]:  #273 (line in Coconut source)
    """
    runResolverState :: ResolverState a -> ResolverContext -> GQLResult a
    -- for one that doesn't need another monad
    """  #277 (line in Coconut source)
    _coconut_case_match_to_3 = _run(asResolver(m), ctx, (), _Log())  #278 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #279 (line in Coconut source)
    if TYPE_CHECKING:  #279 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #279 (line in Coconut source)
        found = _coconut.unmatched  #279 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #279 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_3, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #279 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #279 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2):  #279 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_24[0]  #279 (line in Coconut source)
                _coconut_case_match_check_3 = True  #279 (line in Coconut source)
    if _coconut_case_match_check_3:  #279 (line in Coconut source)
        found = _coconut_match_set_name_found  #279 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #279 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure((found, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #279 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #279 (line in Coconut source)
        return found  #280 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #281 (line in Coconut source)
        raise TypeError(  #282 (line in Coconut source)
            "this has to be found without running another monad's actions")  #283 (line in Coconut source)


# What they can do:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResolverState)  #273 (line in Coconut source)


def _throw(err: _coconut.typing.Union[GQLError, str]) -> Resolver:  #290 (line in Coconut source)
    return _Bind(_Ask(_coconut_complex_partial(_failure, {1: asError(err)}, 2, ())), _Throw)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #290 (line in Coconut source)


def _failure(ctx: ResolverContext, err: GQLError) -> _coconut.typing.Sequence[GQLError]:  #294 (line in Coconut source)
    _coconut_where_place_0 = ctx.currentSelection.selectionPosition  #304 (line in Coconut source)
    _coconut_where_name_0 = ctx.currentSelection.selectionName  #305 (line in Coconut source)


    return [internal(at(err.__mappend__(". " + _described(ctx)), _coconut_where_place_0))  #295 (line in Coconut source)
        if isInternal(err)  #296 (line in Coconut source)
        else at(  #297 (line in Coconut source)
            asError(f"Failure on Resolving Field {quoted(_coconut_where_name_0)}: ")  #298 (line in Coconut source)
            .__mappend__(err)  #299 (line in Coconut source)
            .__mappend__(_described(ctx) if ctx.config.debug else ""), _coconut_where_place_0),]  #300 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #294 (line in Coconut source)


def _described(ctx: ResolverContext) -> str:  #308 (line in Coconut source)
    """Everything about where it is."""  #309 (line in Coconut source)
    return "".join(  #310 (line in Coconut source)
        [f"\n\n{label}:\n{'-' * 50}\n\n{text}\n\n" for label, text in [  #311 (line in Coconut source)
            ("Current Type", ctx.currentType.typeName),  #312 (line in Coconut source)
            ("Current Selection", render(ctx.currentSelection)),  #313 (line in Coconut source)
            ("OperationDefinition", render(ctx.operation)),  #314 (line in Coconut source)
            ("SchemaDefinition", render(ctx.schema))]])  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #308 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #320 (line in Coconut source)

def given(x: _coconut_typevar_A_3) -> ResolverState[_coconut_typevar_A_3]:  #320 (line in Coconut source)
    """
    pure :: a -> Resolver o e m a
    """  #323 (line in Coconut source)
    return _Return(x)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(given)  #320 (line in Coconut source)


def throwErrors(errors: _coconut.typing.Iterable[GQLError]) -> Resolver:  #327 (line in Coconut source)
    """Several errors, as they are."""  #328 (line in Coconut source)
    return _Throw(list(errors))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwErrors)  #327 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def liftResult(found: Result[GQLError, _coconut_typevar_A_4]) -> ResolverState[_coconut_typevar_A_4]:  #332 (line in Coconut source)
    """
    liftResult :: MonadResolver m => GQLResult a -> m a
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(resultOr)(_Throw, _Return, found)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftResult)  #332 (line in Coconut source)


def resolveAll(ms: _coconut.typing.Iterable[T.Any]) -> Resolver:  #339 (line in Coconut source)
    """
    sequenceA :: [Resolver o e m a] -> Resolver o e m [a]
    -- each one's result, one after the other, or all of their errors
    """  #343 (line in Coconut source)
    return _All(list(ms))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveAll)  #339 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def rootFields(root: T.Any) -> Resolver:  #347 (line in Coconut source)
    """An operation's fields, or what finds them."""  #348 (line in Coconut source)
    if isResolver(root):  #349 (line in Coconut source)
        return _coconut_tail_call_of(asResolver)(root)  #349 (line in Coconut source)
    return _Return(root)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rootFields)  #347 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #352 (line in Coconut source)

def asks(func: _coconut.typing.Callable[[ResolverContext], _coconut_typevar_A_5]) -> ResolverState[_coconut_typevar_A_5]:  #352 (line in Coconut source)
    """
    asks :: MonadReader ResolverContext m => (ResolverContext -> a) -> m a
    """  #355 (line in Coconut source)
    return _Ask(func)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #352 (line in Coconut source)


def getArguments() -> ResolverState[Arguments]:  #359 (line in Coconut source)
    """
    getArguments :: MonadResolver m => m (Arguments VALID)
    -- those of the field that's being resolved
    """  #363 (line in Coconut source)
    return _Ask(((lambda _coconut_obj: _coconut_obj.currentSelection.selectionArguments) if TYPE_CHECKING else _coconut.operator.attrgetter("currentSelection.selectionArguments")))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getArguments)  #359 (line in Coconut source)


def withArguments(func: _coconut.typing.Callable[[Arguments], T.Any]) -> Resolver:  #367 (line in Coconut source)
    """
    withArguments :: MonadResolver m => (Arguments VALID -> m a) -> m a
    """  #370 (line in Coconut source)
    return _Bind(getArguments(), func)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArguments)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def getArgument(name: str) -> ResolverState[Value]:  #374 (line in Coconut source)
    """
    getArgument :: MonadResolver m => FieldName -> m (Value VALID)
    -- which is Null, if there's none
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(getArguments().__fmap__)(lambda args: args[name].argumentValue if name in args else Null())  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getArgument)  #374 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #382 (line in Coconut source)

def publish(events: _coconut.typing.Iterable[_coconut_typevar_E_1]) -> Resolver[MUTATION, _coconut_typevar_E_1, T.Any, Unit]:  #382 (line in Coconut source)
    """
    publish :: MonadOperation m ~ MUTATION => [MonadEvent m] -> m ()
    -- tells whoever subscribed to them, once the mutation has succeeded
    """  #386 (line in Coconut source)
    return _Note(lambda log: ((), log._replace(events=[*log.events, *events])))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publish)  #382 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #390 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #390 (line in Coconut source)
if TYPE_CHECKING:  #390 (line in Coconut source)
    class _coconut_data_fields_SubscriptionField(_coconut.typing.Tuple['_coconut_typevar_C_0', '_coconut_typevar_A_6'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_A_6]):  #390 (line in Coconut source)
        __match_args__ = ('channel', 'unSubscribe')  #390 (line in Coconut source)
        def __new__(cls, channel: '_coconut_typevar_C_0', unSubscribe: '_coconut_typevar_A_6'):  #390 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def channel(self) -> '_coconut_typevar_C_0':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def unSubscribe(self) -> '_coconut_typevar_A_6':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    class _coconut_data_fields_SubscriptionField(_coconut.NamedTuple("SubscriptionField", [("channel", '_coconut_typevar_C_0'), ("unSubscribe", '_coconut_typevar_A_6')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_A_6]):  #390 (line in Coconut source)
        __slots__ = ()  #390 (line in Coconut source)
class SubscriptionField(_coconut_data_fields_SubscriptionField[_coconut_typevar_C_0, _coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_A_6]):  #390 (line in Coconut source)
    """
    data SubscriptionField a = SubscriptionField {channel :: Channel (MonadEvent m), unSubscribe :: a}
    -- a field of a subscription: which events it's for, and its value for each
    """  #394 (line in Coconut source)


    __slots__ = ()  #390 (line in Coconut source)
    _coconut_is_data = True  #390 (line in Coconut source)
    __match_args__ = ('channel', 'unSubscribe')  #390 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #390 (line in Coconut source)
    def __eq__(self, other):  #390 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #390 (line in Coconut source)
    def __hash__(self):  #390 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #390 (line in Coconut source)
    if not TYPE_CHECKING:  #390 (line in Coconut source)
        channel: _coconut_typevar_C_0  #390 (line in Coconut source)
        unSubscribe: _coconut_typevar_A_6  #390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #390 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #390 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (channel, unSubscribe,) = _coconut.data_field_getters(2)  #390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #390 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('channel', 'unSubscribe'))  #390 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #397 (line in Coconut source)

def subscribe(channel: _coconut_typevar_C_1, res: T.Any) -> SubscriptionField[_coconut_typevar_C_1, T.Any]:  #397 (line in Coconut source)
    """
    subscribe :: Channel e -> Resolver QUERY e m (e -> Resolver SUBSCRIPTION e m a) -> SubscriptionField (Resolver SUBSCRIPTION e m a)
    -- the field's value is what res's function gives for each event in the
    --  channel
    """  #402 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(func(event)) for [func, event] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #405 (line in Coconut source)
    else:  #403 (line in Coconut source)
        @_coconut_tco  #403 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #403 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)
            if TYPE_CHECKING:  #403 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #403 (line in Coconut source)
                _coconut_match_set_name_event = _coconut.unmatched  #403 (line in Coconut source)
                func = _coconut.unmatched  #405 (line in Coconut source)
                event = _coconut.unmatched  #405 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #405 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #403 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((func, event))', _coconut_match_args, _coconut_match_kwargs)  #403 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_args[0]  #403 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2)):  #403 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((func, event))', _coconut_match_args, _coconut_match_kwargs)  #403 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_25[0]  #403 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_match_temp_25[1]  #403 (line in Coconut source)
            if _coconut_match_kwargs:  #403 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((func, event))', _coconut_match_args, _coconut_match_kwargs)  #403 (line in Coconut source)
            func = _coconut_match_set_name_func  #403 (line in Coconut source)
            event = _coconut_match_set_name_event  #403 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #403 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((func, event))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #403 (line in Coconut source)
            return _coconut_tail_call_of(func)(event)  #405 (line in Coconut source)

    return SubscriptionField(channel, _Bind(  #403 (line in Coconut source)
        _All([res, _Ask(((lambda _coconut_obj: _coconut_obj.event) if TYPE_CHECKING else _coconut.operator.attrgetter("event")))]),  #404 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(func(event)) for [func, event] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))))  #405 (line in Coconut source)


# The cache of named resolvers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subscribe)  #397 (line in Coconut source)


def useCache(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> Resolver:  #412 (line in Coconut source)
    """Changes what's been cached, and gives something from it."""  #413 (line in Coconut source)
    return _Note(lambda log: second(lambda cache: log._replace(cache=cache), func(log.cache)))  #414 (line in Coconut source)


# Where they are:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useCache)  #412 (line in Coconut source)


def setCurrentType(name: str, m: T.Any) -> Resolver:  #420 (line in Coconut source)
    """
    setCurrentType :: TypeName -> m a -> m a
    """  #423 (line in Coconut source)
    return _Bind(  #424 (line in Coconut source)
        _Ask(lambda ctx: ctx.schema.lookupType(name)),  #425 (line in Coconut source)
        lambda found: maybe(  #426 (line in Coconut source)
            _throw(internal(f"Unknown type {quoted(name)}.")),  #427 (line in Coconut source)
            lambda tp: _Local(_coconut.operator.methodcaller("_replace", currentType=tp), m),  #428 (line in Coconut source)
            found))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCurrentType)  #420 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def updateCurrentType(name: Maybe[str], m: T.Any) -> Resolver:  #434 (line in Coconut source)
    """
    updateCurrentType :: Maybe TypeName -> m a -> m a
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(asResolver(m), _coconut_complex_partial(setCurrentType, {1: m}, 2, ()), name)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateCurrentType)  #434 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def _field_type(tp: TypeDefinition, name: str) -> Maybe[str]:  #441 (line in Coconut source)
    _coconut_case_match_to_4 = tp.typeContent  #442 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #443 (line in Coconut source)
    if TYPE_CHECKING:  #443 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #443 (line in Coconut source)
        _coconut_match_set_name_fields = _coconut.unmatched  #443 (line in Coconut source)
        fields = _coconut.unmatched  #443 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #443 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #443 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #443 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_26[1]  #443 (line in Coconut source)
            _coconut_case_match_check_4 = True  #443 (line in Coconut source)
    if _coconut_case_match_check_4:  #443 (line in Coconut source)
        fields = _coconut_match_set_name_fields  #443 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in fields):  #443 (line in Coconut source)
        _coconut_case_match_check_4 = False  #443 (line in Coconut source)

    if _coconut_case_match_check_4 is True:  #443 (line in Coconut source)
        if TYPE_CHECKING:  #443 (line in Coconut source)
            assert name in fields  #443 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #443 (line in Coconut source)
            fields[name].fieldType.typeConName)  #444 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #446 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #446 (line in Coconut source)
            fields = _coconut.unmatched  #446 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, DataInterface if TYPE_CHECKING or _coconut_type(DataInterface) is _coconut_type else _coconut_checkable(DataInterface)):  #446 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_4, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #446 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #446 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_27[0]  #446 (line in Coconut source)
                _coconut_case_match_check_4 = True  #446 (line in Coconut source)
        if _coconut_case_match_check_4:  #446 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #446 (line in Coconut source)
        if _coconut_case_match_check_4 and not (name in fields):  #446 (line in Coconut source)
            _coconut_case_match_check_4 = False  #446 (line in Coconut source)

        if _coconut_case_match_check_4 is True:  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                assert name in fields  #446 (line in Coconut source)
            return _coconut_tail_call_of(Just)(  #446 (line in Coconut source)
                fields[name].fieldType.typeConName)  #447 (line in Coconut source)
    if TYPE_CHECKING:  #449 (line in Coconut source)
        fields = _coconut_sentinel  #449 (line in Coconut source)
    return nothing  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_type)  #441 (line in Coconut source)


def inSelectionField(selection: Field, m: T.Any) -> Resolver:  #452 (line in Coconut source)
    """
    inSelectionField :: Selection VALID -> m b -> m b
    """  #455 (line in Coconut source)
    return _Bind(  #456 (line in Coconut source)
        _Ask(lambda ctx: _field_type(ctx.currentType, selection.selectionName)),  #457 (line in Coconut source)
        _coconut_complex_partial(updateCurrentType, {1: _Local(_coconut.operator.methodcaller("_replace", currentSelection=selection), m)}, 2, ()))  #458 (line in Coconut source)


# Answers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inSelectionField)  #452 (line in Coconut source)


class _coconut_union_ResponseEvent(_coconut.union_base):  #465 (line in Coconut source)
    """
    data ResponseEvent event m
      = Publish event
      | Subscribe {subChannel :: Channel event, subRes :: event -> m GQLResponse}
    """  #470 (line in Coconut source)
    __slots__ = ()  #465 (line in Coconut source)
    if TYPE_CHECKING:  #465 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Publish], _coconut.typing.Type[Subscribe]], ...]]'  #465 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ResponseEvent]]'  #465 (line in Coconut source)
    else:  #465 (line in Coconut source)
        _coconut_union_variants = ('Publish', 'Subscribe')  #465 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ResponseEvent = _coconut.class_named(_coconut_py_str('ResponseEvent'))(_coconut_union_ResponseEvent)  #465 (line in Coconut source)
class Publish(_coconut_union_ResponseEvent, _coconut.NamedTuple("Publish", [("event", 'T.Any')]), _coconut.union_variant):  #471 (line in Coconut source)
    __slots__ = ()  #471 (line in Coconut source)
    _coconut_is_data = True  #471 (line in Coconut source)
    __match_args__ = ('event',)  #471 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #471 (line in Coconut source)
    def __eq__(self, other):  #471 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #471 (line in Coconut source)
    def __hash__(self):  #471 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #471 (line in Coconut source)
    if not TYPE_CHECKING:  #471 (line in Coconut source)
        event: T.Any  #471 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #471 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #471 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #471 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #471 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #471 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (event,) = _coconut.data_field_getters(1)  #471 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #471 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('event',))  #471 (line in Coconut source)
class Subscribe(_coconut_union_ResponseEvent, _coconut.NamedTuple("Subscribe", [("subChannel", 'T.Any'), ("subRes", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #472 (line in Coconut source)
    __slots__ = ()  #472 (line in Coconut source)
    _coconut_is_data = True  #472 (line in Coconut source)
    __match_args__ = ('subChannel', 'subRes')  #472 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #472 (line in Coconut source)
    def __eq__(self, other):  #472 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #472 (line in Coconut source)
    def __hash__(self):  #472 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #472 (line in Coconut source)
    if not TYPE_CHECKING:  #472 (line in Coconut source)
        subChannel: T.Any  #472 (line in Coconut source)
        subRes: _coconut.typing.Callable[[T.Any], T.Any]  #472 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #472 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #472 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #472 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #472 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #472 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (subChannel, subRes,) = _coconut.data_field_getters(2)  #472 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #472 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('subChannel', 'subRes'))  #472 (line in Coconut source)


if TYPE_CHECKING:  #465 (line in Coconut source)
    ResponseEvent: _coconut.typing.TypeAlias = Publish | Subscribe  #465 (line in Coconut source)
else:  #465 (line in Coconut source)
    _coconut_union_ResponseEvent.__union_variants__ = (Publish, Subscribe)  #465 (line in Coconut source)
    _coconut_union_ResponseEvent.__union__ = _coconut_union_ResponseEvent  #465 (line in Coconut source)
    ResponseEvent = _coconut_union_ResponseEvent  #465 (line in Coconut source)

@_coconut_tco  #475 (line in Coconut source)
def runResolver(channels: Maybe[T.Any], m: T.Any, ctx: ResolverContext) -> T.Any:  #475 (line in Coconut source)
    """
    runResolver ::
      Maybe (Selection VALID -> ResolverState (Channel e)) ->
      m ValidValue -> ResolverContext -> ResponseStream e m ValidValue
    -- as an action that gives a Result with the events, and the value. For a
    --  subscription, all that it does at first is to subscribe.
    """  #482 (line in Coconut source)
    if TYPE_CHECKING:  #483 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((list(map(Publish, events)), x)) for [events, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #487 (line in Coconut source)
    else:  #483 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #483 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #483 (line in Coconut source)
            if TYPE_CHECKING:  #483 (line in Coconut source)
                _coconut_match_set_name_events = _coconut.unmatched  #483 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #483 (line in Coconut source)
                events = _coconut.unmatched  #487 (line in Coconut source)
                x = _coconut.unmatched  #487 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #487 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #483 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((events, x))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_args[0]  #483 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 2)):  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((events, x))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            _coconut_match_set_name_events = _coconut_match_temp_28[0]  #483 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[1]  #483 (line in Coconut source)
            if _coconut_match_kwargs:  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((events, x))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            events = _coconut_match_set_name_events  #483 (line in Coconut source)
            x = _coconut_match_set_name_x  #483 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #483 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((events, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #483 (line in Coconut source)
            return (list(map(Publish, events)), x)  #487 (line in Coconut source)

    if ctx.operation.operationType == _AST.OPERATION_SUBSCRIPTION:  #485 (line in Coconut source)
        return _coconut_tail_call_of(pure)(_subscription(channels, m, ctx))  #484 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #486 (line in Coconut source)
            (_coconut.operator.methodcaller("__fmap__", (((lambda _coconut_lambda_arg_0: ([((list(map(Publish, events)), x)) for [events, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)))),  #487 (line in Coconut source)
            runResolverT(m, ctx))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResolver)  #475 (line in Coconut source)


if TYPE_CHECKING:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    def _subscription(channels: Maybe[T.Any], m: T.Any, ctx: ResolverContext) -> GQLResult[T.Any]:  #493 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #493 (line in Coconut source)
            if _coconut.isinstance(channels, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(channels, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #493 (line in Coconut source)
                pass  #493 (line in Coconut source)
            else:  #493 (line in Coconut source)
                _coconut.match_must_be_total(channels)  #493 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #501 (line in Coconut source)
        if _coconut.isinstance(channels, Just):  #495 (line in Coconut source)
            channel = _coconut.data_fields_tuple(_coconut.fields_of(Just)(channels))[0]  #495 (line in Coconut source)
            @_coconut_tco  #498 (line in Coconut source)
            def _coconut_where_answer_0(event: T.Any) -> T.Any:  #498 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(  #498 (line in Coconut source)
                    _response, runResolverT(m, ctx._replace(event=event)))  #499 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_answer_0, None, lambda: {"T": lambda: T})  #498 (line in Coconut source)


            return runResolverState(  #495 (line in Coconut source)
                channel(ctx.currentSelection), ctx  #496 (line in Coconut source)
                ).__fmap__(lambda name: ([Subscribe(name, _coconut_where_answer_0),], Null()))  #497 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #501 (line in Coconut source)
        if _coconut.is_instance(channels, _coconut_case_instance_0):  #501 (line in Coconut source)
            return Failure(  #501 (line in Coconut source)
                _failure(ctx, asError("channel Resolver is not defined")))  #502 (line in Coconut source)


        raise _coconut.NotImplementedError  #493 (line in Coconut source)
else:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    @_coconut_match_params('1 channels, m, ctx', {"channels": 'Maybe[T.Any]', "m": 'T.Any', "ctx": 'ResolverContext', "return": 'GQLResult[T.Any]'})  #493 (line in Coconut source)
    def _subscription(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #493 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #493 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #493 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #493 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #493 (line in Coconut source)
        if not _coconut_match_check_1:  #495 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #495 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)):  #495 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #495 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #495 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #495 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #495 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_30  #495 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_31  #495 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #495 (line in Coconut source)
                        _coconut_match_set_name_channel = _coconut_match_temp_32[0]  #495 (line in Coconut source)
                        if not _coconut_match_kwargs:  #495 (line in Coconut source)
                            _coconut_match_check_1 = True  #495 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #495 (line in Coconut source)
                        _coconut_match_check_1 = None  #495 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #495 (line in Coconut source)
            if _coconut_match_check_1:  #495 (line in Coconut source)
                channel = _coconut_match_set_name_channel  #495 (line in Coconut source)
                m = _coconut_match_set_name_m  #495 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #495 (line in Coconut source)

                @_coconut_tco  #498 (line in Coconut source)
                def _coconut_where_answer_0(event: T.Any) -> T.Any:  #499 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(  #498 (line in Coconut source)
                        _response, runResolverT(m, ctx._replace(event=event)))  #499 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_answer_0, None, lambda: {"T": lambda: T})  #498 (line in Coconut source)


                return _coconut_tail_call_of(runResolverState(  #495 (line in Coconut source)
                    channel(ctx.currentSelection), ctx  #496 (line in Coconut source)
                    ).__fmap__)(lambda name: ([Subscribe(name, _coconut_where_answer_0),], Null()))  #497 (line in Coconut source)


        if not _coconut_match_check_1:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #501 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #501 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #501 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #501 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_34  #501 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #501 (line in Coconut source)
                        if not _coconut_match_kwargs:  #501 (line in Coconut source)
                            _coconut_match_check_1 = True  #501 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #501 (line in Coconut source)
                        _coconut_match_check_1 = None  #501 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, Nothing, 'Nothing', 0, ())  #501 (line in Coconut source)
            if _coconut_match_check_1:  #501 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #501 (line in Coconut source)

                return _coconut_tail_call_of(Failure)(  #501 (line in Coconut source)
                    _failure(ctx, asError("channel Resolver is not defined")))  #502 (line in Coconut source)



        if not _coconut_match_check_1:  #493 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _subscription', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #493 (line in Coconut source)




@_coconut_tco  #506 (line in Coconut source)
def _response(found: GQLResult[T.Any]) -> GQLResponse:  #506 (line in Coconut source)
    return _coconut_tail_call_of(renderResponse)(  #506 (line in Coconut source)
        found.__fmap__(_coconut.operator.itemgetter((1))))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #506 (line in Coconut source)


__all__ = [  #511 (line in Coconut source)
    "asks",  #512 (line in Coconut source)
    "asResolver",  #513 (line in Coconut source)
    "getArgument",  #514 (line in Coconut source)
    "getArguments",  #515 (line in Coconut source)
    "given",  #516 (line in Coconut source)
    "inSelectionField",  #517 (line in Coconut source)
    "isResolver",  #518 (line in Coconut source)
    "liftResult",  #519 (line in Coconut source)
    "MUTATION",  #520 (line in Coconut source)
    "Publish",  #521 (line in Coconut source)
    "publish",  #522 (line in Coconut source)
    "QUERY",  #523 (line in Coconut source)
    "resolveAll",  #524 (line in Coconut source)
    "Resolver",  #525 (line in Coconut source)
    "ResolverContext",  #526 (line in Coconut source)
    "ResolverState",  #527 (line in Coconut source)
    "ResponseEvent",  #528 (line in Coconut source)
    "rootFields",  #529 (line in Coconut source)
    "runResolver",  #530 (line in Coconut source)
    "runResolverState",  #531 (line in Coconut source)
    "runResolverT",  #532 (line in Coconut source)
    "setCurrentType",  #533 (line in Coconut source)
    "subscribe",  #534 (line in Coconut source)
    "Subscribe",  #535 (line in Coconut source)
    "SUBSCRIPTION",  #536 (line in Coconut source)
    "SubscriptionField",  #537 (line in Coconut source)
    "throwErrors",  #538 (line in Coconut source)
    "updateCurrentType",  #539 (line in Coconut source)
    "useCache",  #540 (line in Coconut source)
    "withArguments"]  #541 (line in Coconut source)
