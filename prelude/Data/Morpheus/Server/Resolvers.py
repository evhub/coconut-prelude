#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x677904d7

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Server/Resolvers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Server.Resolvers: the values of types, as what an App's fields
are resolved to.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.foldable import toList  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import Resolver  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import ResolverState  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import SubscriptionField  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import asResolver  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import given  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import isResolver  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import liftResult  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import resolveAll  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import throwErrors  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import withArguments  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedEnumResolver  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedNullResolver  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedObjectResolver  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolver  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolverRef  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolverResult  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolversValue  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedScalarResolver  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedUnionResolver  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import OperationResolvers  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResEnum  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResLazy  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResList  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResNull  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResolverEntry  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResolverValue  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResRef  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResScalar  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import Root  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import RootResolverValue  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import asResolverValue  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import mkArgument  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import mkObject  #24 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import requireObject  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Arguments  #50 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Field  #50 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Object  #50 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionSet  #50 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Value  #50 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #57 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import asError  #57 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import internal  #57 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #58 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #58 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import resultOr  #58 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ActionKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import Constructor  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import FunctionKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import GuardKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ListKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import MapKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import MaybeKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ScalarKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import TypeKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ValueKind  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import canonical  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import constructorOf  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import decodeValue  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import elementsOf  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import isMissing  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import enumName  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import fieldName  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import isUnionRef  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import kindOf  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import typeName  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import valuesOf  #59 (line in Coconut source)
from prelude.Data.Morpheus.Server.Schema import reachable  #82 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import NamedResolvers  #83 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import NamedResolverT  #83 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import ResolveInterface  #83 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import ResolveType  #83 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import RootResolver  #83 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import Undefined  #83 (line in Coconut source)
from prelude.util import type_parts  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _throw(err: _coconut.typing.Union[GQLError, str]) -> Resolver:  #94 (line in Coconut source)
    return _coconut_tail_call_of(throwErrors)([asError(err),])  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #94 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def _checked(found: GQLResult[_coconut_typevar_A_0]) -> ResolverState[_coconut_typevar_A_0]:  #97 (line in Coconut source)
    """A result, or errors that say which field they're from."""  #98 (line in Coconut source)
    return _coconut_tail_call_of(resultOr)(_coconut_base_compose(_coconut_builtin_partial(map, T.cast(T.Any, Resolver).__throwError__), (resolveAll, 0, False)), given, found)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #97 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def toAction(x: T.Any) -> Resolver:  #102 (line in Coconut source)
    """
    lift :: m a -> Resolver o e m a
    -- which an action of the monad inside doesn't need here, if it's a
    --  field's value, and neither does a value need pure
    """  #107 (line in Coconut source)
    if isResolver(x):  #110 (line in Coconut source)
        return _coconut_tail_call_of(asResolver)(x)  #109 (line in Coconut source)
    if (isinstance)(x, Monadic):  #112 (line in Coconut source)
        return T.cast(T.Any, Resolver).__lift__(x)  #111 (line in Coconut source)
    return _coconut_tail_call_of(given)(x)  #113 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAction)  #102 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def deriveResolver(tp: T.Any, x: T.Any) -> ResolverValue:  #120 (line in Coconut source)
    """
    deriveResolver :: GQLResolver m resolver => resolver -> m (ResolverValue m)
    -- a value of type tp
    """  #124 (line in Coconut source)
    while True:  #120 (line in Coconut source)
        _coconut_case_match_to_0 = kindOf(tp)  #124 (line in Coconut source)
        if not TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #126 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #126 (line in Coconut source)
            _coconut_match_set_name_encode = _coconut.unmatched  #126 (line in Coconut source)
            encode = _coconut.unmatched  #126 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ScalarKind if TYPE_CHECKING or _coconut_type(ScalarKind) is _coconut_type else _coconut_checkable(ScalarKind)):  #126 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, ScalarKind, 'ScalarKind', 3)  # type: _coconut_matched_fields  #126 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #126 (line in Coconut source)
                _coconut_match_set_name_encode = _coconut_match_temp_1[1]  #126 (line in Coconut source)
                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0:  #126 (line in Coconut source)
            encode = _coconut_match_set_name_encode  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            return _coconut_tail_call_of(ResScalar)(encode(x))  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #127 (line in Coconut source)
                _coconut_match_set_name_none = _coconut.unmatched  #127 (line in Coconut source)
                none = _coconut.unmatched  #127 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MaybeKind if TYPE_CHECKING or _coconut_type(MaybeKind) is _coconut_type else _coconut_checkable(MaybeKind)):  #127 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, MaybeKind, 'MaybeKind', 3)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #127 (line in Coconut source)
                    _coconut_match_set_name_none = _coconut_match_temp_0[2]  #127 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_case_match_check_0:  #127 (line in Coconut source)
                none = _coconut_match_set_name_none  #127 (line in Coconut source)
            if _coconut_case_match_check_0 and not (isMissing(x, none)):  #127 (line in Coconut source)
                _coconut_case_match_check_0 = False  #127 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
                if TYPE_CHECKING:  #127 (line in Coconut source)
                    assert isMissing(x, none)  #127 (line in Coconut source)
                return _coconut_tail_call_of(ResNull)()  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut.unmatched  #128 (line in Coconut source)
                elem = _coconut.unmatched  #128 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, MaybeKind if TYPE_CHECKING or _coconut_type(MaybeKind) is _coconut_type else _coconut_checkable(MaybeKind))):  #128 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, MaybeKind, 'MaybeKind', 3) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #128 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #128 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_2[0]  #128 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_case_match_check_0:  #128 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #128 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #128 (line in Coconut source)
                try:  #128 (line in Coconut source)
                    _coconut_tre_check_0 = deriveResolver is _coconut_recursive_func_0  #128 (line in Coconut source)
                except _coconut.NameError:  #128 (line in Coconut source)
                    _coconut_tre_check_0 = False  #128 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #128 (line in Coconut source)
                    (tp, x,) = (  #128 (line in Coconut source)
                        elem, x.x if (isinstance)(x, Just) else x,)  #129 (line in Coconut source)
                    continue  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    return _coconut_tail_call_of(deriveResolver)(  #128 (line in Coconut source)
                        elem, x.x if (isinstance)(x, Just) else x)  #129 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut.unmatched  #131 (line in Coconut source)
                elem = _coconut.unmatched  #131 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ListKind if TYPE_CHECKING or _coconut_type(ListKind) is _coconut_type else _coconut_checkable(ListKind)):  #131 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, ListKind, 'ListKind', 2)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #131 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_3[0]  #131 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #131 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                return _coconut_tail_call_of(ResList)(  #131 (line in Coconut source)
                    [deriveResolver(elem, y) for y in elementsOf(x)])  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
                _coconut_match_set_name_pair = _coconut.unmatched  #134 (line in Coconut source)
                pair = _coconut.unmatched  #134 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MapKind if TYPE_CHECKING or _coconut_type(MapKind) is _coconut_type else _coconut_checkable(MapKind)):  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, MapKind, 'MapKind', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #134 (line in Coconut source)
                    _coconut_match_set_name_pair = _coconut_match_temp_4[0]  #134 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_case_match_check_0:  #134 (line in Coconut source)
                pair = _coconut_match_set_name_pair  #134 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
                return _coconut_tail_call_of(ResList)([deriveResolver(pair, y) for y in x.items()])  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut.unmatched  #135 (line in Coconut source)
                elem = _coconut.unmatched  #135 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ActionKind if TYPE_CHECKING or _coconut_type(ActionKind) is _coconut_type else _coconut_checkable(ActionKind)):  #135 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, ActionKind, 'ActionKind', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #135 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_5[0]  #135 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_case_match_check_0:  #135 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #135 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
                return _coconut_tail_call_of(_acting)(elem, x)  #135 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
                _coconut_match_set_name_params = _coconut.unmatched  #136 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #136 (line in Coconut source)
                params = _coconut.unmatched  #136 (line in Coconut source)
                result = _coconut.unmatched  #136 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, FunctionKind if TYPE_CHECKING or _coconut_type(FunctionKind) is _coconut_type else _coconut_checkable(FunctionKind)):  #136 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, FunctionKind, 'FunctionKind', 2)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #136 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_6[0]  #136 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_6[1]  #136 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_case_match_check_0:  #136 (line in Coconut source)
                params = _coconut_match_set_name_params  #136 (line in Coconut source)
                result = _coconut_match_set_name_result  #136 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
                return _coconut_tail_call_of(ResLazy)(withArguments(  #136 (line in Coconut source)
                    lambda args: _checked(_decoded(params, args)).__fmap__(  #137 (line in Coconut source)
                        lambda xs: deriveResolver(result, x(*xs)))))  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
                _coconut_match_set_name_interface = _coconut.unmatched  #141 (line in Coconut source)
                _coconut_match_set_name_possible = _coconut.unmatched  #141 (line in Coconut source)
                interface = _coconut.unmatched  #141 (line in Coconut source)
                possible = _coconut.unmatched  #141 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, GuardKind if TYPE_CHECKING or _coconut_type(GuardKind) is _coconut_type else _coconut_checkable(GuardKind)):  #141 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, GuardKind, 'GuardKind', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #141 (line in Coconut source)
                    _coconut_match_set_name_interface = _coconut_match_temp_7[0]  #141 (line in Coconut source)
                    _coconut_match_set_name_possible = _coconut_match_temp_7[1]  #141 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_case_match_check_0:  #141 (line in Coconut source)
                interface = _coconut_match_set_name_interface  #141 (line in Coconut source)
                possible = _coconut_match_set_name_possible  #141 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
                _coconut_case_match_to_1 = x  #142 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #143 (line in Coconut source)
                if TYPE_CHECKING:  #143 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #143 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #143 (line in Coconut source)
                    y = _coconut.unmatched  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, ResolveInterface if TYPE_CHECKING or _coconut_type(ResolveInterface) is _coconut_type else _coconut_checkable(ResolveInterface)):  #143 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, ResolveInterface, 'ResolveInterface', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8[0]  #143 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #143 (line in Coconut source)
                if _coconut_case_match_check_1:  #143 (line in Coconut source)
                    y = _coconut_match_set_name_y  #143 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #143 (line in Coconut source)
                    return _coconut_tail_call_of(deriveResolver)(interface, y)  #143 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #144 (line in Coconut source)
                    if TYPE_CHECKING:  #144 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #144 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #144 (line in Coconut source)
                        y = _coconut.unmatched  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, ResolveType if TYPE_CHECKING or _coconut_type(ResolveType) is _coconut_type else _coconut_checkable(ResolveType)):  #144 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, ResolveType, 'ResolveType', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #144 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_9[0]  #144 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #144 (line in Coconut source)
                    if _coconut_case_match_check_1:  #144 (line in Coconut source)
                        y = _coconut_match_set_name_y  #144 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #144 (line in Coconut source)
                        return _coconut_tail_call_of(deriveResolver)(possible, y)  #144 (line in Coconut source)
                if TYPE_CHECKING:  #145 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #145 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_1, (_coconut.unhandled_data_type(ResolveInterface, 1)[0] or ResolveInterface, _coconut.unhandled_data_type(ResolveType, 1)[0] or ResolveType))  #145 (line in Coconut source)
                y = _coconut_case_match_to_1  #145 (line in Coconut source)
                return _coconut_tail_call_of(deriveResolver)(possible, y)  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ValueKind if TYPE_CHECKING or _coconut_type(ValueKind) is _coconut_type else _coconut_checkable(ValueKind)):  #146 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, ValueKind, 'ValueKind', 0)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #146 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
                return _coconut_tail_call_of(asResolverValue)(x)  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut.unmatched  #147 (line in Coconut source)
                cons = _coconut.unmatched  #147 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #147 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #147 (line in Coconut source)
                    _coconut_match_set_name_cons = _coconut_match_temp_11[0]  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_0:  #147 (line in Coconut source)
                cons = _coconut_match_set_name_cons  #147 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
                return _coconut_tail_call_of(_constructed)(tp, cons, constructorOf(cons, x), x)  #147 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{typeName(tp, False)} can't be the type of a result")  #148 (line in Coconut source)
        return None  #120 (line in Coconut source)


_coconut_recursive_func_0 = deriveResolver  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveResolver)  #120 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _decoded(params: _coconut.typing.Sequence[T.Any], args: Arguments) -> GQLResult[_coconut.typing.Sequence[T.Any]]:  #151 (line in Coconut source)
    """
    useDecodeArguments :: UseDeriving gql val -> Arguments VALID -> ResolverState a
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(each)(_coconut_complex_partial(  #155 (line in Coconut source)
        decodeValue, {1:  #156 (line in Coconut source)
            Object(frozendict({name: x.argumentValue for name, x in args.items()}))}, 2, ()),  #157 (line in Coconut source)
        params)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #151 (line in Coconut source)


if TYPE_CHECKING:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def _acting(elem: T.Any, x: T.Any) -> ResolverValue:  #163 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, NamedResolverT, 'NamedResolverT', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SubscriptionField, 'SubscriptionField', 2)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        if _coconut.isinstance(x, NamedResolverT):  #165 (line in Coconut source)
            dependency = _coconut.data_fields_tuple(_coconut.fields_of(NamedResolverT)(x))[0]  #165 (line in Coconut source)
            return ResLazy(toAction(dependency).__fmap__(_coconut_partial(_reference, elem)))  #166 (line in Coconut source)
        if _coconut.isinstance(x, SubscriptionField):  #167 (line in Coconut source)
            res = _coconut.data_fields_tuple(_coconut.fields_of(SubscriptionField)(x))[1]  #167 (line in Coconut source)
            return (deriveResolver(elem, res)  #168 (line in Coconut source)
                if (isinstance)(kindOf(elem), ActionKind)  #169 (line in Coconut source)
                else _acting(elem, res))  #170 (line in Coconut source)
        return ResLazy(toAction(x).__fmap__(_coconut_partial(deriveResolver, elem)))  #172 (line in Coconut source)


else:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    @_coconut_match_params('0 elem, x', {"elem": 'T.Any', "x": 'T.Any', "return": 'ResolverValue'})  #163 (line in Coconut source)
    def _acting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)

        while True:  #163 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #163 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
            if not _coconut_match_check_0:  #165 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("elem" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_args[0]  #165 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #165 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, NamedResolverT if TYPE_CHECKING or _coconut_type(NamedResolverT) is _coconut_type else _coconut_checkable(NamedResolverT)):  #165 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, NamedResolverT, 'NamedResolverT', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #165 (line in Coconut source)
                            _coconut_match_set_name_dependency = _coconut_match_temp_13[0]  #165 (line in Coconut source)
                            if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                _coconut_match_check_0 = True  #165 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #165 (line in Coconut source)
                            _coconut_match_check_0 = None  #165 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, NamedResolverT, 'NamedResolverT', 1, ())  #165 (line in Coconut source)
                if _coconut_match_check_0:  #165 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #165 (line in Coconut source)
                    dependency = _coconut_match_set_name_dependency  #165 (line in Coconut source)

                    return _coconut_tail_call_of(ResLazy)(toAction(dependency).__fmap__(_coconut_partial(_reference, elem)))  #166 (line in Coconut source)

            if not _coconut_match_check_0:  #167 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("elem" not in _coconut_match_kwargs):  #167 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_args[0]  #167 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, SubscriptionField if TYPE_CHECKING or _coconut_type(SubscriptionField) is _coconut_type else _coconut_checkable(SubscriptionField)):  #167 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, SubscriptionField, 'SubscriptionField', 2)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #167 (line in Coconut source)
                            _coconut_match_set_name_res = _coconut_match_temp_15[1]  #167 (line in Coconut source)
                            if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                _coconut_match_check_0 = True  #167 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #167 (line in Coconut source)
                            _coconut_match_check_0 = None  #167 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, SubscriptionField, 'SubscriptionField', 2, ())  #167 (line in Coconut source)
                if _coconut_match_check_0:  #167 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #167 (line in Coconut source)
                    res = _coconut_match_set_name_res  #167 (line in Coconut source)

                    if (isinstance)(kindOf(elem), ActionKind):  #169 (line in Coconut source)
                        return _coconut_tail_call_of(deriveResolver)(elem, res)  #168 (line in Coconut source)
                    try:  #170 (line in Coconut source)
                        _coconut_tre_check_0 = _acting is _coconut_recursive_func_1  #170 (line in Coconut source)
                    except _coconut.NameError:  #170 (line in Coconut source)
                        _coconut_tre_check_0 = False  #170 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #170 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (elem, res,), {}  #167 (line in Coconut source)
                        continue  #167 (line in Coconut source)
                    else:  #170 (line in Coconut source)
                        return _coconut_tail_call_of(_acting)(elem, res)  #170 (line in Coconut source)


            if not _coconut_match_check_0:  #172 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("elem" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("elem")  #172 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #172 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_16  #172 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_0 = True  #172 (line in Coconut source)
                if _coconut_match_check_0:  #172 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #172 (line in Coconut source)
                    x = _coconut_match_set_name_x  #172 (line in Coconut source)

                    return _coconut_tail_call_of(ResLazy)(toAction(x).__fmap__(_coconut_partial(deriveResolver, elem)))  #172 (line in Coconut source)



            if not _coconut_match_check_0:  #163 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _acting', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #163 (line in Coconut source)
            return None  #163 (line in Coconut source)

    _coconut_recursive_func_1 = _acting  #163 (line in Coconut source)



if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _constructed(tp: T.Any, cons: _coconut.typing.Sequence[Constructor], con: Constructor, x: T.Any) -> ResolverValue:  #175 (line in Coconut source)
        """
    fromGRep ::
      (MonadError GQLError m, GQLType a) => f a -> GRepValue (m (ResolverValue m)) -> ResolverValue m
    """  #175 (line in Coconut source)

        _coconut_case_tp_0 = tp  #181 (line in Coconut source)
        if not con.fields:  #181 (line in Coconut source)
            return ResEnum(enumName(_coconut_case_tp_0, con))  #181 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((cons,)))  #182 (line in Coconut source)
        if _coconut.isinstance(cons, _coconut.abc.Sequence) and not _coconut.isinstance(cons, (_coconut.str, _coconut.bytes)) and _coconut.len(cons) == 1:  #182 (line in Coconut source)
            return mkObject(typeName(tp, False), _entries(tp, con, x))  #182 (line in Coconut source)
        _coconut_case_con_0 = _coconut_sentinel  #183 (line in Coconut source)
        _coconut_case_tp_1 = tp  #183 (line in Coconut source)
        _coconut_case_x_0 = x  #183 (line in Coconut source)
        if isUnionRef(_coconut_case_tp_1, False, _coconut_case_con_0):  #183 (line in Coconut source)
            return deriveResolver(_coconut_case_con_0.fields[0].type_, valuesOf(_coconut_case_con_0, _coconut_case_x_0)[0])  #184 (line in Coconut source)
        return mkObject(con.name(), _entries(tp, con, x))  #185 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('2 tp, cons, con, x', {"tp": 'T.Any', "cons": '_coconut.typing.Sequence[Constructor]', "con": 'Constructor', "x": 'T.Any', "return": 'ResolverValue'})  #175 (line in Coconut source)
    def _constructed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    fromGRep ::
      (MonadError GQLError m, GQLType a) => f a -> GRepValue (m (ResolverValue m)) -> ResolverValue m
    """  #175 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_1:  #181 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs) and ("con" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_args[2]  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #181 (line in Coconut source)
                con = _coconut_match_set_name_con  #181 (line in Coconut source)
                if not con.fields:  #181 (line in Coconut source)

                    return _coconut_tail_call_of(ResEnum)(enumName(tp, con))  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_1 = False  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #182 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("con")  #182 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 1):  #182 (line in Coconut source)
                    _coconut_match_set_name_con = _coconut_match_temp_19  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #182 (line in Coconut source)
                con = _coconut_match_set_name_con  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #182 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, [_], con, x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)

                return _coconut_tail_call_of(mkObject)(typeName(tp, False), _entries(tp, con, x))  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #183 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("con")  #183 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_21  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #183 (line in Coconut source)
                con = _coconut_match_set_name_con  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)
                if isUnionRef(tp, False, con):  #183 (line in Coconut source)

                    return _coconut_tail_call_of(deriveResolver)(con.fields[0].type_, valuesOf(con, x)[0])  #184 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_1 = False  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("con")  #185 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #185 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_23  #185 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #185 (line in Coconut source)
                con = _coconut_match_set_name_con  #185 (line in Coconut source)
                x = _coconut_match_set_name_x  #185 (line in Coconut source)

                return _coconut_tail_call_of(mkObject)(con.name(), _entries(tp, con, x))  #185 (line in Coconut source)



        if _coconut_match_check_1 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constructed', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




def _entries(tp: T.Any, con: Constructor, x: T.Any) -> _coconut.typing.Sequence[ResolverEntry]:  #188 (line in Coconut source)
    return [(name, _when_asked(field.type_, y))  #189 (line in Coconut source)
        for name, field, y in zip(_names(tp)[con.name()], con.fields, valuesOf(con, x))]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #188 (line in Coconut source)


@memoize(4096)  #194 (line in Coconut source)
@_coconut_lazy_annotated  #195 (line in Coconut source)
def _names(tp: T.Any) -> T.Mapping[str, _coconut.typing.Sequence[str]]:  #195 (line in Coconut source)
    """What the fields of a type's constructors are called."""  #196 (line in Coconut source)
    _coconut_case_match_to_2 = kindOf(tp)  #197 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_match_set_name_cons = _coconut.unmatched  #198 (line in Coconut source)
        cons = _coconut.unmatched  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #198 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_2, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #198 (line in Coconut source)
            _coconut_match_set_name_cons = _coconut_match_temp_25[0]  #198 (line in Coconut source)
            _coconut_case_match_check_2 = True  #198 (line in Coconut source)
    if _coconut_case_match_check_2:  #198 (line in Coconut source)
        cons = _coconut_match_set_name_cons  #198 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #198 (line in Coconut source)
        return {con.name(): [fieldName(tp, field) for field in con.fields] for con in cons}  #199 (line in Coconut source)
    return {}  #200 (line in Coconut source)



@_coconut_tco  #203 (line in Coconut source)
def _when_asked(tp: T.Any, x: T.Any) -> ResolverValue:  #203 (line in Coconut source)
    """A value that's only looked into if it's selected."""  #204 (line in Coconut source)
    if (isinstance)(kindOf(tp), (ScalarKind, ActionKind, FunctionKind)):  #207 (line in Coconut source)
        return _coconut_tail_call_of(deriveResolver)(tp, x)  #206 (line in Coconut source)
    return _coconut_tail_call_of(ResLazy)(given(x).__fmap__(_coconut_partial(deriveResolver, tp)))  #208 (line in Coconut source)


# Subscriptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_when_asked)  #203 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _channel(tp: T.Any, x: T.Any, root: Field) -> ResolverState[T.Any]:  #215 (line in Coconut source)
    """
    resolverChannels :: subs m -> Selection VALID -> ResolverState (Channel (MonadEvent m))
    -- the channel of the field that's subscribed to
    """  #219 (line in Coconut source)
    _coconut_case_match_to_3 = root.selectionContent  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_sentinel  #221 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_3, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet))  #221 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #221 (line in Coconut source)
            _coconut_match_set_name_sel = _coconut.unmatched  #221 (line in Coconut source)
            sel = _coconut.unmatched  #221 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet))):  #221 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_3, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #221 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_temp_26[0]  #221 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 1):  #221 (line in Coconut source)
                    _coconut_match_set_name_sel = _coconut_match_temp_27[0]  #221 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27[0]  #221 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #221 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_3:  #221 (line in Coconut source)
            sel = _coconut_match_set_name_sel  #221 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #221 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case SelectionSet([class Field() as sel])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #221 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            assert _coconut.isinstance(sel, Field)  #221 (line in Coconut source)
        _coconut_where_fields_0 = zip(_constructor(tp, x).fields, valuesOf(_constructor(tp, x), x))  #226 (line in Coconut source)
        _coconut_where_found_0 = next((  #227 (line in Coconut source)
                (field.type_, y)  #229 (line in Coconut source)
                for field, y in  #230 (line in Coconut source)
                _coconut_where_fields_0 if fieldName(tp, field) == sel.selectionName),  #231 (line in Coconut source)
            None)  #233 (line in Coconut source)
        if _coconut_where_found_0 is None:  #222 (line in Coconut source)
            return _coconut_tail_call_of(_throw)(internal("invalid subscription: no channel is selected."))  #222 (line in Coconut source)
        return _coconut_tail_call_of(_channel_of)(_coconut_where_found_0[0], _coconut_where_found_0[1], sel.selectionArguments)  #224 (line in Coconut source)

    if _coconut_case_match_check_3 is False:  #235 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #235 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet))):  #235 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_3, SelectionSet, 'SelectionSet', 1) if TYPE_CHECKING or _coconut_match_temp_26 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #235 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #235 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #235 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #235 (line in Coconut source)
            return _coconut_tail_call_of(_throw)(internal(  #235 (line in Coconut source)
                "invalid subscription: there can be only one top level selection"))  #236 (line in Coconut source)
    return _coconut_tail_call_of(_throw)(internal("invalid subscription: expected selectionSet"))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_channel)  #215 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def _constructor(tp: T.Any, x: T.Any) -> Constructor:  #241 (line in Coconut source)
    _coconut_case_match_to_4 = kindOf(tp)  #242 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        _coconut_match_set_name_cons = _coconut.unmatched  #243 (line in Coconut source)
        cons = _coconut.unmatched  #243 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #243 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_4, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #243 (line in Coconut source)
            _coconut_match_set_name_cons = _coconut_match_temp_30[0]  #243 (line in Coconut source)
            _coconut_case_match_check_4 = True  #243 (line in Coconut source)
    if _coconut_case_match_check_4:  #243 (line in Coconut source)
        cons = _coconut_match_set_name_cons  #243 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #243 (line in Coconut source)
        return _coconut_tail_call_of(constructorOf)(cons, x)  #243 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{x!r} isn't an object, so it can't be a subscription's")  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #241 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _channel_of(tp: T.Any, x: T.Any, args: Arguments) -> ResolverState[T.Any]:  #247 (line in Coconut source)
    """
    getChannel :: GetChannel val e a => a -> ChannelRes e
    """  #250 (line in Coconut source)
    _coconut_case_match_to_5 = kindOf(tp)  #251 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #252 (line in Coconut source)
    if TYPE_CHECKING:  #252 (line in Coconut source)
        _coconut_match_set_name_params = _coconut.unmatched  #252 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #252 (line in Coconut source)
        params = _coconut.unmatched  #252 (line in Coconut source)
        result = _coconut.unmatched  #252 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, FunctionKind if TYPE_CHECKING or _coconut_type(FunctionKind) is _coconut_type else _coconut_checkable(FunctionKind)):  #252 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_5, FunctionKind, 'FunctionKind', 2)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #252 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_match_temp_31[0]  #252 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_31[1]  #252 (line in Coconut source)
            _coconut_case_match_check_5 = True  #252 (line in Coconut source)
    if _coconut_case_match_check_5:  #252 (line in Coconut source)
        params = _coconut_match_set_name_params  #252 (line in Coconut source)
        result = _coconut_match_set_name_result  #252 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #252 (line in Coconut source)
        return _coconut_tail_call_of(_checked(_decoded(params, args)).__bind__)(  #252 (line in Coconut source)
            lambda xs: _channel_of(result, x(*xs), args))  #253 (line in Coconut source)
    return _coconut_tail_call_of(given)(x.channel)  #255 (line in Coconut source)


# Named resolvers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_channel_of)  #247 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _method_of(tp: T.Any) -> Maybe[(_coconut.typing.Tuple[str, T.Any])]:  #261 (line in Coconut source)
    """How a type finds its values: the name of its method, and the method."""  #262 (line in Coconut source)
    _coconut_where_origin_0 = canonical(tp)[0]  #268 (line in Coconut source)
    _coconut_where_name_0 = next((  #269 (line in Coconut source)
            x  #271 (line in Coconut source)
            for x in ("__resolveBatched__", "__resolveNamed__")  #272 (line in Coconut source)
            if (defines)(_coconut_where_origin_0, x)),  #273 (line in Coconut source)
        None)  #275 (line in Coconut source)


    if _coconut_where_name_0 is None:  #264 (line in Coconut source)
        return nothing  #264 (line in Coconut source)
    return _coconut_tail_call_of(Just)((_coconut_where_name_0, method(_coconut_where_origin_0, _coconut_where_name_0)))  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method_of)  #261 (line in Coconut source)


def _dependency(func: T.Any) -> T.Any:  #279 (line in Coconut source)
    """
    type Dep a
    -- the type of the parameter of a type's method
    """  #283 (line in Coconut source)
    return next((tp for name, tp in T.get_type_hints(func).items() if name != "return"), Unit)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dependency)  #279 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _named_resolver(tp: T.Any, name: str, func: T.Any) -> NamedResolver:  #287 (line in Coconut source)
    """
    kindedNamedResolver :: p (f k a) -> [NamedResolver m]
    """  #290 (line in Coconut source)
    _coconut_where_batched_0 = name == "__resolveBatched__"  #295 (line in Coconut source)
    _coconut_where_param_0 = _dependency(func)  #296 (line in Coconut source)
    _coconut_where_dep_0 = type_parts(_coconut_where_param_0)[1][0] if _coconut_where_batched_0 else _coconut_where_param_0  #297 (line in Coconut source)

    @_coconut_tco  #299 (line in Coconut source)
    def _coconut_where_found_1(values: _coconut.typing.Sequence[Value]) -> Resolver:  #299 (line in Coconut source)
        """
            decodeValues :: Proxy a -> [ValidValue] -> m [Maybe a]
            """  #302 (line in Coconut source)
        return _coconut_tail_call_of(_checked(each(_coconut_partial(decodeValue, _coconut_where_dep_0), values)).__bind__)(lambda xs: (  #303 (line in Coconut source)
            toAction(func(xs))  #304 (line in Coconut source)
            if  #305 (line in Coconut source)
            _coconut_where_batched_0 else resolveAll([toAction(func(x)) for x in xs])))  #306 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_found_1, None, lambda: {"_coconut": lambda: _coconut, "Value": lambda: Value, "Resolver": lambda: Resolver})  #299 (line in Coconut source)


    return _coconut_tail_call_of(NamedResolver)(  #291 (line in Coconut source)
        typeName(tp, False),  #292 (line in Coconut source)
        lambda values: _coconut_where_found_1(values).__bind__(lambda xs: resolveAll([_node(tp, x) for x in xs])))  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named_resolver)  #287 (line in Coconut source)


if TYPE_CHECKING:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def _node(tp: T.Any, x: T.Any) -> Resolver[T.Any, T.Any, T.Any, NamedResolverResult]:  #310 (line in Coconut source)
        """
    deriveNamedResolverFun :: UseNamedResolver namedRes res gql val -> [Maybe a] -> m [NamedResolverResult m]
    """  #310 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        if x is None:  #315 (line in Coconut source)
            return given(NamedNullResolver())  #315 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #316 (line in Coconut source)
            return given(NamedNullResolver())  #316 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #317 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #317 (line in Coconut source)
            return _node(tp, _coconut_case_x_1)  #317 (line in Coconut source)
        _coconut_case_match_to_6 = kindOf(tp)  #318 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #320 (line in Coconut source)
        if TYPE_CHECKING:  #320 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #320 (line in Coconut source)
            _coconut_match_set_name_encode = _coconut.unmatched  #320 (line in Coconut source)
            encode = _coconut.unmatched  #320 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, ScalarKind if TYPE_CHECKING or _coconut_type(ScalarKind) is _coconut_type else _coconut_checkable(ScalarKind)):  #320 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_6, ScalarKind, 'ScalarKind', 3)  # type: _coconut_matched_fields  #320 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #320 (line in Coconut source)
                _coconut_match_set_name_encode = _coconut_match_temp_32[1]  #320 (line in Coconut source)
                _coconut_case_match_check_6 = True  #320 (line in Coconut source)
        if _coconut_case_match_check_6:  #320 (line in Coconut source)
            encode = _coconut_match_set_name_encode  #320 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #320 (line in Coconut source)
            return given(NamedScalarResolver(encode(x)))  #320 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #321 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut.unmatched  #321 (line in Coconut source)
                cons = _coconut.unmatched  #321 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #321 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_6, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                if _coconut_match_temp_33 is not None:  #321 (line in Coconut source)
                    _coconut_match_set_name_cons = _coconut_match_temp_33[0]  #321 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #321 (line in Coconut source)
            if _coconut_case_match_check_6:  #321 (line in Coconut source)
                cons = _coconut_match_set_name_cons  #321 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #321 (line in Coconut source)
                return _named_node(tp, cons, constructorOf(cons, x), x)  #321 (line in Coconut source)
        return _throw(  #322 (line in Coconut source)
            internal(f"{typeName(tp, False)} can't have a named resolver"))  #323 (line in Coconut source)


else:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'Resolver[T.Any, T.Any, T.Any, NamedResolverResult]'})  #310 (line in Coconut source)
    def _node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)
        """
    deriveNamedResolverFun :: UseNamedResolver namedRes res gql val -> [Maybe a] -> m [NamedResolverResult m]
    """  #310 (line in Coconut source)
        while True:  #310 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #310 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
            if not _coconut_match_check_2:  #315 (line in Coconut source)
                if _coconut_match_args_len == 2:  #315 (line in Coconut source)
                    if _coconut_match_args[1] is None:  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_2 = True  #315 (line in Coconut source)
                if _coconut_match_check_2:  #315 (line in Coconut source)

                    return _coconut_tail_call_of(given)(NamedNullResolver())  #315 (line in Coconut source)

            if not _coconut_match_check_2:  #316 (line in Coconut source)
                if _coconut_match_args_len == 2:  #316 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #316 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #316 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #316 (line in Coconut source)
                            if not _coconut_match_kwargs:  #316 (line in Coconut source)
                                _coconut_match_check_2 = True  #316 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #316 (line in Coconut source)
                            _coconut_match_check_2 = None  #316 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_34, Nothing, 'Nothing', 0, ())  #316 (line in Coconut source)
                if _coconut_match_check_2:  #316 (line in Coconut source)

                    return _coconut_tail_call_of(given)(NamedNullResolver())  #316 (line in Coconut source)

            if not _coconut_match_check_2:  #317 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #317 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #317 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #317 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #317 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #317 (line in Coconut source)
                            if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                _coconut_match_check_2 = True  #317 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #317 (line in Coconut source)
                            _coconut_match_check_2 = None  #317 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_36, Just, 'Just', 1, ())  #317 (line in Coconut source)
                if _coconut_match_check_2:  #317 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #317 (line in Coconut source)
                    x = _coconut_match_set_name_x  #317 (line in Coconut source)

                    try:  #317 (line in Coconut source)
                        _coconut_tre_check_0 = _node is _coconut_recursive_func_2  #317 (line in Coconut source)
                    except _coconut.NameError:  #317 (line in Coconut source)
                        _coconut_tre_check_0 = False  #317 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #317 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (tp, x,), {}  #317 (line in Coconut source)
                        continue  #317 (line in Coconut source)
                    else:  #317 (line in Coconut source)
                        return _coconut_tail_call_of(_node)(tp, x)  #317 (line in Coconut source)


            if not _coconut_match_check_2:  #318 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #318 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #318 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_38  #318 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_2 = True  #318 (line in Coconut source)
                if _coconut_match_check_2:  #318 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #318 (line in Coconut source)
                    x = _coconut_match_set_name_x  #318 (line in Coconut source)

                    _coconut_case_match_to_6 = kindOf(tp)  #319 (line in Coconut source)
                    _coconut_case_match_check_6 = False  # type: _coconut.bool  #320 (line in Coconut source)
                    if TYPE_CHECKING:  #320 (line in Coconut source)
                        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #320 (line in Coconut source)
                        _coconut_match_set_name_encode = _coconut.unmatched  #320 (line in Coconut source)
                        encode = _coconut.unmatched  #320 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_6, ScalarKind if TYPE_CHECKING or _coconut_type(ScalarKind) is _coconut_type else _coconut_checkable(ScalarKind)):  #320 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_6, ScalarKind, 'ScalarKind', 3)  # type: _coconut_matched_fields  #320 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #320 (line in Coconut source)
                            _coconut_match_set_name_encode = _coconut_match_temp_32[1]  #320 (line in Coconut source)
                            _coconut_case_match_check_6 = True  #320 (line in Coconut source)
                    if _coconut_case_match_check_6:  #320 (line in Coconut source)
                        encode = _coconut_match_set_name_encode  #320 (line in Coconut source)
                    if _coconut_case_match_check_6 is True:  #320 (line in Coconut source)
                        return _coconut_tail_call_of(given)(NamedScalarResolver(encode(x)))  #320 (line in Coconut source)
                    if _coconut_case_match_check_6 is False:  #321 (line in Coconut source)
                        if TYPE_CHECKING:  #321 (line in Coconut source)
                            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #321 (line in Coconut source)
                            _coconut_match_set_name_cons = _coconut.unmatched  #321 (line in Coconut source)
                            cons = _coconut.unmatched  #321 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_6, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #321 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_6, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #321 (line in Coconut source)
                                _coconut_match_set_name_cons = _coconut_match_temp_33[0]  #321 (line in Coconut source)
                                _coconut_case_match_check_6 = True  #321 (line in Coconut source)
                        if _coconut_case_match_check_6:  #321 (line in Coconut source)
                            cons = _coconut_match_set_name_cons  #321 (line in Coconut source)
                        if _coconut_case_match_check_6 is True:  #321 (line in Coconut source)
                            return _coconut_tail_call_of(_named_node)(tp, cons, constructorOf(cons, x), x)  #321 (line in Coconut source)
                    return _coconut_tail_call_of(_throw)(  #322 (line in Coconut source)
                        internal(f"{typeName(tp, False)} can't have a named resolver"))  #323 (line in Coconut source)



            if not _coconut_match_check_2:  #310 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _node', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #310 (line in Coconut source)
            return None  #310 (line in Coconut source)

    _coconut_recursive_func_2 = _node  #310 (line in Coconut source)



if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    def _named_node(tp: T.Any, cons: _coconut.typing.Sequence[Constructor], con: Constructor, x: T.Any) -> Resolver[T.Any, T.Any, T.Any, NamedResolverResult]:  #327 (line in Coconut source)
        """
    convertNamedNode :: f a -> GRepValue (m (ResolverValue m)) -> m (NamedResolverResult m)
    """  #327 (line in Coconut source)

        _coconut_case_tp_2 = tp  #337 (line in Coconut source)
        if not con.fields:  #337 (line in Coconut source)
            return given(NamedEnumResolver(enumName(_coconut_case_tp_2, con)))  #337 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((cons,)))  #338 (line in Coconut source)
        if _coconut.isinstance(cons, _coconut.abc.Sequence) and not _coconut.isinstance(cons, (_coconut.str, _coconut.bytes)) and _coconut.len(cons) == 1:  #338 (line in Coconut source)
            return given(NamedObjectResolver(frozendict(_entries(tp, con, x))))  #338 (line in Coconut source)
        _coconut_case_con_1 = _coconut_sentinel  #339 (line in Coconut source)
        _coconut_case_tp_3 = tp  #339 (line in Coconut source)
        _coconut_case_x_2 = x  #339 (line in Coconut source)
        if isUnionRef(_coconut_case_tp_3, False, _coconut_case_con_1):  #339 (line in Coconut source)
            return _single_reference(_coconut_case_con_1.fields[0].type_, valuesOf(_coconut_case_con_1, _coconut_case_x_2)[0])  #340 (line in Coconut source)
        return _throw("only union references are supported!")  #341 (line in Coconut source)


else:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    @_coconut_match_params('2 tp, cons, con, x', {"tp": 'T.Any', "cons": '_coconut.typing.Sequence[Constructor]', "con": 'Constructor', "x": 'T.Any', "return": 'Resolver[T.Any, T.Any, T.Any, NamedResolverResult]'})  #327 (line in Coconut source)
    def _named_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)
        """
    convertNamedNode :: f a -> GRepValue (m (ResolverValue m)) -> m (NamedResolverResult m)
    """  #327 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #327 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #327 (line in Coconut source)
        if not _coconut_match_check_3:  #337 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs) and ("con" not in _coconut_match_kwargs):  #337 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #337 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_args[2]  #337 (line in Coconut source)
                if not _coconut_match_kwargs:  #337 (line in Coconut source)
                    _coconut_match_check_3 = True  #337 (line in Coconut source)
            if _coconut_match_check_3:  #337 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #337 (line in Coconut source)
                con = _coconut_match_set_name_con  #337 (line in Coconut source)
                if not con.fields:  #337 (line in Coconut source)

                    return _coconut_tail_call_of(given)(NamedEnumResolver(enumName(tp, con)))  #337 (line in Coconut source)
                else:  #337 (line in Coconut source)
                    _coconut_match_check_3 = False  #337 (line in Coconut source)

        if not _coconut_match_check_3:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #338 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #338 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("con")  #338 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #338 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 1):  #338 (line in Coconut source)
                    _coconut_match_set_name_con = _coconut_match_temp_41  #338 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42  #338 (line in Coconut source)
                    if not _coconut_match_kwargs:  #338 (line in Coconut source)
                        _coconut_match_check_3 = True  #338 (line in Coconut source)
            if _coconut_match_check_3:  #338 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #338 (line in Coconut source)
                con = _coconut_match_set_name_con  #338 (line in Coconut source)
                x = _coconut_match_set_name_x  #338 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #338 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, [_], con, x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #338 (line in Coconut source)

                return _coconut_tail_call_of(given)(NamedObjectResolver(frozendict(_entries(tp, con, x))))  #338 (line in Coconut source)

        if not _coconut_match_check_3:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #339 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("con")  #339 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #339 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_43  #339 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_3 = True  #339 (line in Coconut source)
            if _coconut_match_check_3:  #339 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #339 (line in Coconut source)
                con = _coconut_match_set_name_con  #339 (line in Coconut source)
                x = _coconut_match_set_name_x  #339 (line in Coconut source)
                if isUnionRef(tp, False, con):  #339 (line in Coconut source)

                    return _coconut_tail_call_of(_single_reference)(con.fields[0].type_, valuesOf(con, x)[0])  #340 (line in Coconut source)
                else:  #339 (line in Coconut source)
                    _coconut_match_check_3 = False  #339 (line in Coconut source)

        if not _coconut_match_check_3:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 4:  #341 (line in Coconut source)
                if not _coconut_match_kwargs:  #341 (line in Coconut source)
                    _coconut_match_check_3 = True  #341 (line in Coconut source)
            if _coconut_match_check_3:  #341 (line in Coconut source)

                return _coconut_tail_call_of(_throw)("only union references are supported!")  #341 (line in Coconut source)



        if _coconut_match_check_3 is False:  #327 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named_node', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)




if TYPE_CHECKING:  #344 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def _single_reference(tp: T.Any, x: T.Any) -> Resolver[T.Any, T.Any, T.Any, NamedResolverResult]:  #344 (line in Coconut source)
        """
    getRef :: MonadError GQLError m => ResolverValue m -> m NamedResolverRef
    """  #344 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, NamedResolverT, 'NamedResolverT', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
        if _coconut.isinstance(x, NamedResolverT):  #349 (line in Coconut source)
            dependency = _coconut.data_fields_tuple(_coconut.fields_of(NamedResolverT)(x))[0]  #349 (line in Coconut source)
            return toAction(dependency).__bind__(lambda x: given(  #349 (line in Coconut source)
                NamedUnionResolver(NamedResolverRef(typeName(tp, False), [mkArgument(x),]))))  #350 (line in Coconut source)
        return _throw("only resolver references are supported!")  #352 (line in Coconut source)


else:  #344 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    @_coconut_match_params('2 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'Resolver[T.Any, T.Any, T.Any, NamedResolverResult]'})  #344 (line in Coconut source)
    def _single_reference(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #344 (line in Coconut source)
        """
    getRef :: MonadError GQLError m => ResolverValue m -> m NamedResolverRef
    """  #344 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #344 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #344 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #344 (line in Coconut source)
        if not _coconut_match_check_4:  #349 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #349 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #349 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, NamedResolverT if TYPE_CHECKING or _coconut_type(NamedResolverT) is _coconut_type else _coconut_checkable(NamedResolverT)):  #349 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, NamedResolverT, 'NamedResolverT', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #349 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_46[0]  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_4 = True  #349 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #349 (line in Coconut source)
                        _coconut_match_check_4 = None  #349 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_45, NamedResolverT, 'NamedResolverT', 1, ())  #349 (line in Coconut source)
            if _coconut_match_check_4:  #349 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #349 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #349 (line in Coconut source)

                return _coconut_tail_call_of(toAction(dependency).__bind__)(lambda x: given(  #349 (line in Coconut source)
                    NamedUnionResolver(NamedResolverRef(typeName(tp, False), [mkArgument(x),]))))  #350 (line in Coconut source)

        if not _coconut_match_check_4:  #352 (line in Coconut source)
            if _coconut_match_args_len == 2:  #352 (line in Coconut source)
                if not _coconut_match_kwargs:  #352 (line in Coconut source)
                    _coconut_match_check_4 = True  #352 (line in Coconut source)
            if _coconut_match_check_4:  #352 (line in Coconut source)

                return _coconut_tail_call_of(_throw)("only resolver references are supported!")  #352 (line in Coconut source)



        if not _coconut_match_check_4:  #344 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _single_reference', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #344 (line in Coconut source)




@_coconut_tco  #355 (line in Coconut source)
def _reference(tp: T.Any, x: T.Any) -> ResolverValue:  #355 (line in Coconut source)
    """
    packRef :: Applicative m => TypeName -> ValidValue -> ResolverValue m
    -- what x identifies, or x itself if its type doesn't look things up
    """  #359 (line in Coconut source)
    while True:  #355 (line in Coconut source)
        _coconut_case_match_to_7 = kindOf(tp)  #359 (line in Coconut source)
        if not TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_sentinel  #361 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #361 (line in Coconut source)
        if TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #361 (line in Coconut source)
            _coconut_match_set_name_none = _coconut.unmatched  #361 (line in Coconut source)
            none = _coconut.unmatched  #361 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, MaybeKind if TYPE_CHECKING or _coconut_type(MaybeKind) is _coconut_type else _coconut_checkable(MaybeKind)):  #361 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_7, MaybeKind, 'MaybeKind', 3)  # type: _coconut_matched_fields  #361 (line in Coconut source)
            if _coconut_match_temp_47 is not None:  #361 (line in Coconut source)
                _coconut_match_set_name_none = _coconut_match_temp_47[2]  #361 (line in Coconut source)
                _coconut_case_match_check_7 = True  #361 (line in Coconut source)
        if _coconut_case_match_check_7:  #361 (line in Coconut source)
            none = _coconut_match_set_name_none  #361 (line in Coconut source)
        if _coconut_case_match_check_7 and not (isMissing(x, none)):  #361 (line in Coconut source)
            _coconut_case_match_check_7 = False  #361 (line in Coconut source)

        if _coconut_case_match_check_7 is True:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                assert isMissing(x, none)  #361 (line in Coconut source)
            return _coconut_tail_call_of(ResNull)()  #361 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #362 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut.unmatched  #362 (line in Coconut source)
                elem = _coconut.unmatched  #362 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_47 is _coconut_case_match_to_7 or _coconut.isinstance(_coconut_case_match_to_7, MaybeKind if TYPE_CHECKING or _coconut_type(MaybeKind) is _coconut_type else _coconut_checkable(MaybeKind))):  #362 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_7, MaybeKind, 'MaybeKind', 3) if TYPE_CHECKING or _coconut_match_temp_47 is not _coconut_case_match_to_7 else _coconut_case_match_to_7  # type: _coconut_matched_fields  #362 (line in Coconut source)
                if _coconut_match_temp_48 is not None:  #362 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_48[0]  #362 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #362 (line in Coconut source)
            if _coconut_case_match_check_7:  #362 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #362 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #362 (line in Coconut source)
                try:  #362 (line in Coconut source)
                    _coconut_tre_check_0 = _reference is _coconut_recursive_func_3  #362 (line in Coconut source)
                except _coconut.NameError:  #362 (line in Coconut source)
                    _coconut_tre_check_0 = False  #362 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #362 (line in Coconut source)
                    (tp, x,) = (elem, x.x if (isinstance)(x, Just) else x,)  #362 (line in Coconut source)
                    continue  #362 (line in Coconut source)
                else:  #362 (line in Coconut source)
                    return _coconut_tail_call_of(_reference)(elem, x.x if (isinstance)(x, Just) else x)  #362 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #363 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut.unmatched  #363 (line in Coconut source)
                elem = _coconut.unmatched  #363 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, ListKind if TYPE_CHECKING or _coconut_type(ListKind) is _coconut_type else _coconut_checkable(ListKind)):  #363 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_7, ListKind, 'ListKind', 2)  # type: _coconut_matched_fields  #363 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #363 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_49[0]  #363 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #363 (line in Coconut source)
            if _coconut_case_match_check_7:  #363 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #363 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #363 (line in Coconut source)
                return _coconut_tail_call_of(ResList)([_reference(elem, y) for y in elementsOf(x)])  #363 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #364 (line in Coconut source)
            if TYPE_CHECKING:  #364 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #364 (line in Coconut source)
            _coconut_case_match_check_7 = True  #364 (line in Coconut source)
            if _coconut_case_match_check_7 and not ((isinstance)(_method_of(tp), Just)):  #364 (line in Coconut source)
                _coconut_case_match_check_7 = False  #364 (line in Coconut source)

            if _coconut_case_match_check_7 is True:  #364 (line in Coconut source)
                if TYPE_CHECKING:  #364 (line in Coconut source)
                    assert (isinstance)(_method_of(tp), Just)  #364 (line in Coconut source)
                return _coconut_tail_call_of(ResRef)(given(NamedResolverRef(typeName(tp, False), [mkArgument(x),])))  #365 (line in Coconut source)
        return _coconut_tail_call_of(deriveResolver)(tp, x)  #366 (line in Coconut source)
        return None  #355 (line in Coconut source)





_coconut_recursive_func_3 = _reference  #355 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference)  #355 (line in Coconut source)


# Whole APIs:
@_coconut_tco  #372 (line in Coconut source)
def _root(x: T.Any) -> Root:  #372 (line in Coconut source)
    """An operation's fields."""  #373 (line in Coconut source)
    if (isinstance)(x, Undefined):  #376 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)()  #375 (line in Coconut source)
    return _coconut_tail_call_of(liftResult)(requireObject(deriveResolver(type(x), x)))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #372 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def deriveResolvers(root: RootResolver) -> RootResolverValue:  #381 (line in Coconut source)
    """
    deriveResolvers ::
      (Monad m, DERIVE_RESOLVERS (Resolver QUERY e m) query mut sub) =>
      RootResolver m e query mut sub -> GQLResult (RootResolverValue e m)
    """  #386 (line in Coconut source)
    _coconut_where_subscription_0 = root.subscriptionResolver  #395 (line in Coconut source)


    return _coconut_tail_call_of(OperationResolvers)(  #387 (line in Coconut source)
        _root(root.queryResolver),  #388 (line in Coconut source)
        _root(root.mutationResolver),  #389 (line in Coconut source)
        _root(_coconut_where_subscription_0),  #390 (line in Coconut source)
        nothing  #391 (line in Coconut source)
        if (isinstance)(_coconut_where_subscription_0, Undefined)  #392 (line in Coconut source)
        else Just(_coconut_partial(T.cast(T.Any, _channel), type(_coconut_where_subscription_0), _coconut_where_subscription_0)))  #393 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveResolvers)  #381 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def deriveNamedResolvers(api: NamedResolvers) -> RootResolverValue:  #398 (line in Coconut source)
    """
    deriveNamedResolvers ::
      (Monad m, DERIVE_NAMED_RESOLVERS (Resolver QUERY e m) query) =>
      NamedResolvers m e query mut sub -> RootResolverValue e m
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(NamedResolversValue)(frozendict({  #404 (line in Coconut source)
        x.resolverName: x  #405 (line in Coconut source)
        for tp in reachable(api.query)  #406 (line in Coconut source)
        for name, func in toList(_method_of(tp))  #407 (line in Coconut source)
        for x in [_named_resolver(tp, name, func),]}))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveNamedResolvers)  #398 (line in Coconut source)


__all__ = [  #412 (line in Coconut source)
    "deriveNamedResolvers",  #413 (line in Coconut source)
    "deriveResolver",  #414 (line in Coconut source)
    "deriveResolvers",  #415 (line in Coconut source)
    "toAction"]  #416 (line in Coconut source)
