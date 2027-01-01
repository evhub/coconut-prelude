#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x209acc0e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Morpheus/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus: GraphQL APIs from types and the values of their fields (the
morpheus-graphql package). A data type is an object of GraphQL's, whose fields
are values, functions of arguments, or actions; one with a few constructors is
a union, or an enum if none of them have any fields; and a function's
parameter is a data type with the arguments, whose defaults are its fields'.

    data DeityArgs(name: str)

    data Deity(fullName: str, power: str?)

    data Query(deity: DeityArgs -> Monadic[Deity])

    def deity(args: DeityArgs) -> IO[Deity] =
        pure(Deity(args.name, "Shapeshifting"))

    api = interpreter(RootResolver(Query(deity)))
    api('{ deity(name: "Morpheus") { fullName power } }')

What an API is asked is a GQLRequest, or JSON with one. Data.Morpheus.Types has
what types can say about themselves, Data.Morpheus.Subscriptions what sends
events to those who've subscribed to them, Data.Morpheus.Client functions that
ask an API something, Data.Morpheus.Document types that are written from a
schema, and Data.Morpheus.App APIs whose schema comes first.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

import prelude.Data.Morpheus.NamedResolvers  # NOQA (first, since its name is also a type's)  #29 (line in Coconut source)
from prelude.Data.Morpheus.App import App  #30 (line in Coconut source)
from prelude.Data.Morpheus.App import FailApp  #30 (line in Coconut source)
from prelude.Data.Morpheus.App import disableIntrospection  #30 (line in Coconut source)
from prelude.Data.Morpheus.App import eitherSchema  #30 (line in Coconut source)
from prelude.Data.Morpheus.App import mapAPI  #30 (line in Coconut source)
from prelude.Data.Morpheus.App import mkApp  #30 (line in Coconut source)
from prelude.Data.Morpheus.App import runApp  #30 (line in Coconut source)
from prelude.Data.Morpheus.App import withConstraint  #30 (line in Coconut source)
from prelude.Data.Morpheus.App import withDebugger  #30 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import render  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import renderGQLErrors  #42 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import resultOr  #43 (line in Coconut source)
from prelude.Data.Morpheus.Server.Playground import httpPlayground  #44 (line in Coconut source)
from prelude.Data.Morpheus.Server.Resolvers import deriveNamedResolvers  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Resolvers import deriveResolvers  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Schema import deriveSchema  #46 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import NamedResolvers  #47 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import RootResolver  #47 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def deriveApp(api: _coconut.typing.Union[RootResolver, NamedResolvers]) -> App:  #50 (line in Coconut source)
        """
    deriveApp :: DeriveApp f m event qu mu su => f m event qu mu su -> App event m
    """  #50 (line in Coconut source)

        if (isinstance)(api, RootResolver):  #55 (line in Coconut source)
            return resultOr(  #55 (line in Coconut source)
                FailApp, _coconut_complex_partial(mkApp, {1: deriveResolvers(api)}, 2, ()), deriveSchema(*map(type, api)))  #56 (line in Coconut source)
        return resultOr(  #58 (line in Coconut source)
            FailApp,  #59 (line in Coconut source)
            lambda schema: mkApp(schema, deriveNamedResolvers(api)),  #60 (line in Coconut source)
            deriveSchema(*T.cast(NamedResolvers, api)))  #61 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('0 api', {"api": '_coconut.typing.Union[RootResolver, NamedResolvers]', "return": 'App'})  #50 (line in Coconut source)
    def deriveApp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
        """
    deriveApp :: DeriveApp f m event qu mu su => f m event qu mu su -> App event m
    """  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #55 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_match_temp_0  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                api = _coconut_match_set_name_api  #55 (line in Coconut source)
                if (isinstance)(api, RootResolver):  #55 (line in Coconut source)

                    return _coconut_tail_call_of(resultOr)(  #55 (line in Coconut source)
                        FailApp, _coconut_complex_partial(mkApp, {1: deriveResolvers(api)}, 2, ()), deriveSchema(*map(type, api)))  #56 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut_match_check_0 = False  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #58 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_match_temp_1  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                api = _coconut_match_set_name_api  #58 (line in Coconut source)

                return _coconut_tail_call_of(resultOr)(  #58 (line in Coconut source)
                    FailApp,  #59 (line in Coconut source)
                    lambda schema: mkApp(schema, deriveNamedResolvers(api)),  #60 (line in Coconut source)
                    deriveSchema(*T.cast(NamedResolvers, api)))  #61 (line in Coconut source)



        if _coconut_match_check_0 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def deriveApp', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




def interpreter(root: RootResolver) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #65 (line in Coconut source)
    """
    interpreter ::
      (MapAPI a b, RootResolverConstraint m e query mut sub) =>
      RootResolver m e query mut sub -> a -> m b
    """  #70 (line in Coconut source)
    return _coconut_partial(runApp, deriveApp(root))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpreter)  #65 (line in Coconut source)


def debugInterpreter(root: RootResolver) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #74 (line in Coconut source)
    """
    debugInterpreter ::
      (MapAPI a b, RootResolverConstraint m e query mut sub) =>
      RootResolver m e query mut sub -> a -> m b
    -- whose errors say where they're from
    """  #80 (line in Coconut source)
    return _coconut_partial(runApp, withDebugger(deriveApp(root)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(debugInterpreter)  #74 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def printSchema(root: RootResolver) -> str:  #84 (line in Coconut source)
    """
    printSchema ::
      RootResolverConstraint m event query mut sub =>
      proxy (RootResolver m event query mut sub) -> ByteString
    -- RootResolver(Query) with just the types is enough
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(resultOr)(renderGQLErrors, render, deriveSchema(*(  #91 (line in Coconut source)
        x if (_coconut.isinstance)(x, type) else type(x) for x in root)))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printSchema)  #84 (line in Coconut source)


__all__ = [  #96 (line in Coconut source)
    "App",  #97 (line in Coconut source)
    "debugInterpreter",  #98 (line in Coconut source)
    "deriveApp",  #99 (line in Coconut source)
    "disableIntrospection",  #100 (line in Coconut source)
    "eitherSchema",  #101 (line in Coconut source)
    "httpPlayground",  #102 (line in Coconut source)
    "interpreter",  #103 (line in Coconut source)
    "mapAPI",  #104 (line in Coconut source)
    "NamedResolvers",  #105 (line in Coconut source)
    "printSchema",  #106 (line in Coconut source)
    "RootResolver",  #107 (line in Coconut source)
    "runApp",  #108 (line in Coconut source)
    "withConstraint",  #109 (line in Coconut source)
    "withDebugger"]  #110 (line in Coconut source)
