#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfa80b1cf

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/App/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.App: GraphQL APIs from a schema and the resolvers of its fields
(the morpheus-graphql-app package), for when the schema comes first. To have
the schema made from your types instead, see Data.Morpheus.

    app = mkApp(schema, queryFields({
        "deity": getArgument("name").__bind__(findDeity),
    }))
    runApp(app, '{ deity(name: "Morpheus") { power } }')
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import either  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #16 (line in Coconut source)
from prelude.Data.Aeson import encode  #16 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import ResolverContext  #17 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ObjectTypeResolver  #18 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import OperationResolvers  #18 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import RootResolverValue  #18 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolving import runRootResolverValue  #21 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Stitching import stitchResolvers  #22 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Stitching import stitchSchemas  #22 (line in Coconut source)
from prelude.Data.Morpheus.Core import internalSchema  #23 (line in Coconut source)
from prelude.Data.Morpheus.Core import parseRequest  #23 (line in Coconut source)
from prelude.Data.Morpheus.Core import validateSchema  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Field  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Operation  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionSet  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import mergeSchema  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import render  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #27 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Config  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import defaultConfig  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLRequest  #29 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import renderResponse  #29 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Query import validateRequest  #30 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Failure  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Result  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failedAll  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import resultOr  #31 (line in Coconut source)


#: type APIConstraint = Schema VALID -> Operation VALID -> Either String ()
if TYPE_CHECKING:  #37 (line in Coconut source)
    APIConstraint = _coconut.TypeAliasType("APIConstraint", '_coconut.typing.Callable[[Schema, Operation], Either[str, T.Any]]')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    APIConstraint = _coconut_type_alias('APIConstraint', '_coconut.typing.Callable[[Schema, Operation], Either[str, T.Any]]', _coconut.globals())  #37 (line in Coconut source)



class AppData(_coconut.NamedTuple("AppData", [("appResolvers", 'RootResolverValue'), ("appSchema", 'Schema'), ("appFullSchema", 'Schema'), ("appConfig", 'Config'), ("constraints", '_coconut.typing.Sequence[APIConstraint]')])):  #40 (line in Coconut source)
    """
    data AppData event m s = AppData
      { appConfig :: Config, constraints :: [APIConstraint],
        appResolvers :: RootResolverValue event m, appSchema :: Schema s }
    -- and the schema with what's in every schema, which requests go by
    """  #52 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('appResolvers', 'appSchema', 'appFullSchema', 'appConfig', 'constraints')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        appResolvers: RootResolverValue  #40 (line in Coconut source)
        appSchema: Schema  #40 (line in Coconut source)
        appFullSchema: Schema  #40 (line in Coconut source)
        appConfig: Config  #40 (line in Coconut source)
        constraints: _coconut.typing.Sequence[APIConstraint]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appResolvers, appSchema, appFullSchema, appConfig, constraints,) = _coconut.data_field_getters(5)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls,  #40 (line in Coconut source)
        appResolvers: RootResolverValue,  #41 (line in Coconut source)
        appSchema: Schema,  #42 (line in Coconut source)
        appFullSchema: Schema,  #43 (line in Coconut source)
        appConfig: Config=defaultConfig,  #44 (line in Coconut source)
        constraints: _coconut.typing.Sequence[APIConstraint]=()):  #45 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (appResolvers, appSchema, appFullSchema, appConfig, constraints))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #40 (line in Coconut source)
        _field_defaults = {"appConfig": __new__.__defaults__[0], "constraints": __new__.__defaults__[1]}  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appResolvers', 'appSchema', 'appFullSchema', 'appConfig', 'constraints'))  #40 (line in Coconut source)

_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_App: 'App[_coconut.typing.Any, _coconut.typing.Any]'  #55 (line in Coconut source)
class _coconut_union_App(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0]):  #55 (line in Coconut source)
    """
    data App event m = App {app :: AppData event m VALID} | FailApp {appErrors :: GQLErrors}
    -- a Semigroup: `<>` joins the schemas and the resolvers of both
    """  #59 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_App[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #55 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_App[_coconut.typing.Any, _coconut.typing.Any]]]'  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        _coconut_union_variants = ('RunnableApp', 'FailApp')  #55 (line in Coconut source)

    if TYPE_CHECKING:  #64 (line in Coconut source)
        @_coconut_tco  #64 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[RunnableApp[_coconut_typevar_E_0, _coconut_typevar_M_0], FailApp[_coconut_typevar_E_0, _coconut_typevar_M_0]], other: App[T.Any, T.Any]) -> App[_coconut_typevar_E_0, _coconut_typevar_M_0]:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #64 (line in Coconut source)
                if _coconut.isinstance(self, FailApp):  #64 (line in Coconut source)
                    pass  #64 (line in Coconut source)
                elif _coconut.isinstance(self, RunnableApp):  #64 (line in Coconut source)
                    _coconut.match_unhandled(self)  #64 (line in Coconut source)
                    if _coconut.isinstance(other, FailApp) or _coconut.isinstance(other, RunnableApp):  #64 (line in Coconut source)
                        pass  #64 (line in Coconut source)
                    else:  #64 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut.match_unhandled(self)  #64 (line in Coconut source)
                    if _coconut.isinstance(other, FailApp):  #64 (line in Coconut source)
                        pass  #64 (line in Coconut source)
                    else:  #64 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #64 (line in Coconut source)
            _coconut_case_item_0 = other  #66 (line in Coconut source)
            if _coconut.isinstance(self, FailApp) and _coconut.bool():  #66 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, FailApp)  #66 (line in Coconut source)
                xs = self.appErrors  #66 (line in Coconut source)
                ys = _coconut_case_item_0.appErrors  #66 (line in Coconut source)
                return FailApp([*xs, *ys])  #66 (line in Coconut source)
            if _coconut.isinstance(self, FailApp):  #67 (line in Coconut source)
                _coconut_case_x_0 = self  #67 (line in Coconut source)
                return _coconut_case_x_0  #67 (line in Coconut source)
            if _coconut.isinstance(other, FailApp):  #68 (line in Coconut source)
                _coconut_case_y_0 = other  #68 (line in Coconut source)
                return _coconut_case_y_0  #68 (line in Coconut source)
            _coconut_case_item_1 = other  #69 (line in Coconut source)
            if _coconut.isinstance(self, RunnableApp) and _coconut.bool():  #69 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, RunnableApp)  #69 (line in Coconut source)
                _coconut_case_x_1 = self.app  #69 (line in Coconut source)
                _coconut_case_y_1 = _coconut_case_item_1.app  #69 (line in Coconut source)
                _coconut_where_parts_0: _coconut.typing.Sequence[T.Any] = [  #77 (line in Coconut source)
                    stitchResolvers(_coconut_case_x_1.appResolvers, _coconut_case_y_1.appResolvers),  #78 (line in Coconut source)
                    stitchSchemas(_coconut_case_x_1.appSchema, _coconut_case_y_1.appSchema)]  #79 (line in Coconut source)

                if TYPE_CHECKING:  #69 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_app_data(schema, resolvers)) for [resolvers, schema] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #71 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    @_coconut_tco  #69 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #69 (line in Coconut source)
                    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
                        if TYPE_CHECKING:  #69 (line in Coconut source)
                            _coconut_match_set_name_resolvers = _coconut.unmatched  #69 (line in Coconut source)
                            _coconut_match_set_name_schema = _coconut.unmatched  #69 (line in Coconut source)
                            resolvers = _coconut.unmatched  #71 (line in Coconut source)
                            schema = _coconut.unmatched  #71 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)
                        if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #69 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #69 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #69 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((resolvers, schema))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #69 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #69 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((resolvers, schema))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
                        _coconut_match_set_name_resolvers = _coconut_match_temp_0[0]  #69 (line in Coconut source)
                        _coconut_match_set_name_schema = _coconut_match_temp_0[1]  #69 (line in Coconut source)
                        if _coconut_match_kwargs:  #69 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((resolvers, schema))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
                        resolvers = _coconut_match_set_name_resolvers  #69 (line in Coconut source)
                        schema = _coconut_match_set_name_schema  #69 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #69 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((resolvers, schema))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
                        return _coconut_tail_call_of(_app_data)(schema, resolvers)  #71 (line in Coconut source)

                return ((resultOr)(FailApp, RunnableApp,  #75 (line in Coconut source)
                    each(ident, _coconut_where_parts_0)  #70 (line in Coconut source)
                    .__bind__((((lambda _coconut_lambda_arg_0: ([(_app_data(schema, resolvers)) for [resolvers, schema] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #71 (line in Coconut source)
                    .__fmap__(  #72 (line in Coconut source)
                        _coconut.operator.methodcaller("_replace", appConfig=_coconut_case_y_1.appConfig, constraints=[*_coconut_case_x_1.constraints, *_coconut_case_y_1.constraints]))))  #73 (line in Coconut source)

            raise _coconut.NotImplementedError  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        @_coconut_tco  #64 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'App[T.Any, T.Any]', "return": 'App[_coconut_typevar_E_0, _coconut_typevar_M_0]'}, classdict=_coconut.locals())  #64 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #64 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #64 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
            if not _coconut_match_check_0:  #66 (line in Coconut source)
                if not TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], FailApp)) if _coconut_match_args_len == 2 else False  #66 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #66 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #66 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #66 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[1]  #66 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, FailApp))) and (_coconut.isinstance(_coconut_match_temp_2, FailApp)):  #66 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is FailApp and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, FailApp, 'FailApp', 1)  #66 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FailApp and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, FailApp, 'FailApp', 1)  #66 (line in Coconut source)
                            if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_4 is not None):  #66 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_3[0]  #66 (line in Coconut source)
                                _coconut_match_set_name_ys = _coconut_match_temp_4[0]  #66 (line in Coconut source)
                                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                    _coconut_match_check_0 = True  #66 (line in Coconut source)
                    if _coconut_match_check_0:  #66 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #66 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #66 (line in Coconut source)

                        return FailApp([*xs, *ys])  #66 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #67 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #67 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #67 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, FailApp)):  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
                    if _coconut_match_check_0:  #67 (line in Coconut source)
                        x = _coconut_match_set_name_x  #67 (line in Coconut source)

                        return x  #67 (line in Coconut source)

            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, FailApp):  #68 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_6  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    y = _coconut_match_set_name_y  #68 (line in Coconut source)

                    return y  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
                if _coconut_match_args_len == 2:  #69 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #69 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #69 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_7, RunnableApp)) and (_coconut.isinstance(_coconut_match_temp_8, RunnableApp)):  #69 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is RunnableApp and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, RunnableApp, 'RunnableApp', 1)  #69 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is RunnableApp and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, RunnableApp, 'RunnableApp', 1)  #69 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #69 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #69 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_10[0]  #69 (line in Coconut source)
                            if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    x = _coconut_match_set_name_x  #69 (line in Coconut source)
                    y = _coconut_match_set_name_y  #69 (line in Coconut source)

                    _coconut_where_parts_0: _coconut.typing.Sequence[T.Any] = [  #77 (line in Coconut source)
                        stitchResolvers(x.appResolvers, y.appResolvers),  #78 (line in Coconut source)
                        stitchSchemas(x.appSchema, y.appSchema)]  #79 (line in Coconut source)

                    if TYPE_CHECKING:  #69 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_app_data(schema, resolvers)) for [resolvers, schema] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #71 (line in Coconut source)
                    else:  #69 (line in Coconut source)
                        @_coconut_tco  #69 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #69 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
                            if TYPE_CHECKING:  #69 (line in Coconut source)
                                _coconut_match_set_name_resolvers = _coconut.unmatched  #69 (line in Coconut source)
                                _coconut_match_set_name_schema = _coconut.unmatched  #69 (line in Coconut source)
                                resolvers = _coconut.unmatched  #71 (line in Coconut source)
                                schema = _coconut.unmatched  #71 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)
                            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #69 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #69 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #69 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((resolvers, schema))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_args[0]  #69 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #69 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((resolvers, schema))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
                            _coconut_match_set_name_resolvers = _coconut_match_temp_0[0]  #69 (line in Coconut source)
                            _coconut_match_set_name_schema = _coconut_match_temp_0[1]  #69 (line in Coconut source)
                            if _coconut_match_kwargs:  #69 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((resolvers, schema))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
                            resolvers = _coconut_match_set_name_resolvers  #69 (line in Coconut source)
                            schema = _coconut_match_set_name_schema  #69 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #69 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((resolvers, schema))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
                            return _coconut_tail_call_of(_app_data)(schema, resolvers)  #71 (line in Coconut source)

                    return _coconut_tail_call_of((resultOr))(FailApp, RunnableApp,  #75 (line in Coconut source)
                        each(ident, _coconut_where_parts_0)  #70 (line in Coconut source)
                        .__bind__((((lambda _coconut_lambda_arg_0: ([(_app_data(schema, resolvers)) for [resolvers, schema] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #71 (line in Coconut source)
                        .__fmap__(  #72 (line in Coconut source)
                            _coconut.operator.methodcaller("_replace", appConfig=y.appConfig, constraints=[*x.constraints, *y.constraints])))  #73 (line in Coconut source)


            if _coconut_match_check_0 is False:  #64 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




    if TYPE_CHECKING:  #82 (line in Coconut source)
        @_coconut_tco  #82 (line in Coconut source)
        def __renderGQL__(self: _coconut.typing.Union[RunnableApp[_coconut_typevar_E_0, _coconut_typevar_M_0], FailApp[_coconut_typevar_E_0, _coconut_typevar_M_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #82 (line in Coconut source)
                if _coconut.isinstance(self, RunnableApp) or _coconut.isinstance(self, FailApp):  #82 (line in Coconut source)
                    pass  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #82 (line in Coconut source)
            if _coconut.isinstance(self, RunnableApp):  #84 (line in Coconut source)
                app = self.app  #84 (line in Coconut source)
                return render(app.appSchema)  #84 (line in Coconut source)
            if _coconut.isinstance(self, FailApp):  #85 (line in Coconut source)
                errors = self.appErrors  #85 (line in Coconut source)
                return encode(list(errors)).decode("utf-8")  #85 (line in Coconut source)


            raise _coconut.NotImplementedError  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        @_coconut_tco  #82 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #82 (line in Coconut source)
        def __renderGQL__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #82 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #82 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #82 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
            if not _coconut_match_check_1:  #84 (line in Coconut source)
                if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, RunnableApp):  #84 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is RunnableApp and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, RunnableApp, 'RunnableApp', 1)  #84 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_app = _coconut_match_temp_12[0]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    app = _coconut_match_set_name_app  #84 (line in Coconut source)

                    return _coconut_tail_call_of(render)(app.appSchema)  #84 (line in Coconut source)

            if not _coconut_match_check_1:  #85 (line in Coconut source)
                if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, FailApp):  #85 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is FailApp and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, FailApp, 'FailApp', 1)  #85 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #85 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_14[0]  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_1 = True  #85 (line in Coconut source)
                if _coconut_match_check_1:  #85 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #85 (line in Coconut source)

                    return _coconut_tail_call_of(encode(list(errors)).decode)("utf-8")  #85 (line in Coconut source)



            if _coconut_match_check_1 is False:  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __renderGQL__', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_App = _coconut.class_named(_coconut_py_str('App'))(_coconut_union_App)  #55 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields_RunnableApp(_coconut.typing.Tuple['AppData'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0]):  #60 (line in Coconut source)
        __match_args__ = ('app',)  #60 (line in Coconut source)
        def __new__(cls, app: 'AppData') -> 'RunnableApp[_coconut.typing.Any, _coconut.typing.Any]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def app(self) -> 'AppData':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields_RunnableApp(_coconut.NamedTuple("RunnableApp", [("app", 'AppData')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class RunnableApp(_coconut_union_App[_coconut_typevar_E_0, _coconut_typevar_M_0], _coconut_data_fields_RunnableApp[_coconut_typevar_E_0, _coconut_typevar_M_0], _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('app',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        app: AppData  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (app,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('app',))  #60 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_fields_FailApp(_coconut.typing.Tuple['_coconut.typing.Sequence[GQLError]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0]):  #61 (line in Coconut source)
        __match_args__ = ('appErrors',)  #61 (line in Coconut source)
        def __new__(cls, appErrors: '_coconut.typing.Sequence[GQLError]') -> 'FailApp[_coconut.typing.Any, _coconut.typing.Any]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def appErrors(self) -> '_coconut.typing.Sequence[GQLError]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields_FailApp(_coconut.NamedTuple("FailApp", [("appErrors", '_coconut.typing.Sequence[GQLError]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class FailApp(_coconut_union_App[_coconut_typevar_E_0, _coconut_typevar_M_0], _coconut_data_fields_FailApp[_coconut_typevar_E_0, _coconut_typevar_M_0], _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('appErrors',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        appErrors: _coconut.typing.Sequence[GQLError]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appErrors,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appErrors',))  #61 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    App: _coconut.typing.TypeAlias = _coconut.typing.Union[RunnableApp[_coconut_typevar_E_0, _coconut_typevar_M_0], FailApp[_coconut_typevar_E_0, _coconut_typevar_M_0]]  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _coconut_union_App.__union_variants__ = (RunnableApp, FailApp)  #55 (line in Coconut source)
    _coconut_union_App.__union__ = _coconut_union_App  #55 (line in Coconut source)
    App = _coconut_union_App  #55 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def _app_data(schema: Schema, resolvers: RootResolverValue) -> GQLResult[AppData]:  #88 (line in Coconut source)
    return _coconut_tail_call_of(mergeSchema(internalSchema(), schema).__fmap__)(_coconut_partial(AppData, resolvers, schema))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_app_data)  #88 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def mkApp(schema: Schema, resolvers: RootResolverValue) -> App:  #92 (line in Coconut source)
    """
    mkApp :: ValidateSchema s => Schema s -> RootResolverValue e m -> App e m
    -- which only ever answers with the schema's errors, if it has any
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((resultOr))(FailApp, RunnableApp,  #97 (line in Coconut source)
        validateSchema(True, defaultConfig, schema)  #98 (line in Coconut source)
        .__bind__(_coconut_complex_partial(_app_data, {1: resolvers}, 2, ())))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkApp)  #92 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def queryFields(fields: ObjectTypeResolver) -> RootResolverValue:  #104 (line in Coconut source)
    """The resolvers of an API that only has queries."""  #105 (line in Coconut source)
    return _coconut_tail_call_of(OperationResolvers)(fields)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryFields)  #104 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _validated(app: AppData, request: GQLRequest) -> GQLResult[ResolverContext]:  #109 (line in Coconut source)
    return _coconut_tail_call_of(parseRequest(request)  #110 (line in Coconut source)
        .__bind__(_coconut_partial(validateRequest, app.appConfig, app.appFullSchema))  #111 (line in Coconut source)
        .__bind__)(lambda operation: (  #112 (line in Coconut source)
            each(lambda constraint: either(  #113 (line in Coconut source)
                lambda message: failed("API Constraint: " + message),  #114 (line in Coconut source)
                Success,  #115 (line in Coconut source)
                constraint(app.appFullSchema, operation)),  #116 (line in Coconut source)
            app.constraints).__fmap__(const(ResolverContext(  #117 (line in Coconut source)
                Field(  #118 (line in Coconut source)
                    operation.operationPosition, nothing, "Root", frozendict(), frozendict(),  #119 (line in Coconut source)
                    SelectionSet(operation.operationSelection)),  #120 (line in Coconut source)
                app.appFullSchema,  #122 (line in Coconut source)
                operation,  #123 (line in Coconut source)
                app.appConfig,  #124 (line in Coconut source)
                app.appFullSchema.roots()[operation.operationType])))))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validated)  #109 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def runAppStream(app: App, request: GQLRequest) -> T.Any:  #131 (line in Coconut source)
    """
    runAppStream :: Monad m => App event m -> GQLRequest -> ResponseStream event m (Value VALID)
    -- an action that gives a Result, with a list of events and the answer
    """  #135 (line in Coconut source)
    _coconut_case_match_to_0 = app  #136 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #137 (line in Coconut source)
        _coconut_match_set_name_errors = _coconut.unmatched  #137 (line in Coconut source)
        errors = _coconut.unmatched  #137 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FailApp):  #137 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FailApp and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FailApp, 'FailApp', 1)  #137 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #137 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_match_temp_15[0]  #137 (line in Coconut source)
            _coconut_case_match_check_0 = True  #137 (line in Coconut source)
    if _coconut_case_match_check_0:  #137 (line in Coconut source)
        errors = _coconut_match_set_name_errors  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
        return _coconut_tail_call_of(pure)(failedAll(errors))  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #138 (line in Coconut source)
            x = _coconut.unmatched  #138 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, RunnableApp):  #138 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is RunnableApp and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, RunnableApp, 'RunnableApp', 1)  #138 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #138 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16[0]  #138 (line in Coconut source)
                _coconut_case_match_check_0 = True  #138 (line in Coconut source)
        if _coconut_case_match_check_0:  #138 (line in Coconut source)
            x = _coconut_match_set_name_x  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
            return _coconut_tail_call_of(resultOr)(_coconut_base_compose(  #138 (line in Coconut source)
                Failure, (pure, 0, False)),  #139 (line in Coconut source)
                _coconut_partial(runRootResolverValue, x.appResolvers),  #140 (line in Coconut source)
                _validated(x, request))  #141 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, FailApp) or _coconut.isinstance(_coconut_case_match_to_0, RunnableApp):  #136 (line in Coconut source)
                _coconut.match_already_handled()  #136 (line in Coconut source)
            else:  #136 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #136 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #136 (line in Coconut source)

    raise _coconut_MatchError('match app:', _coconut_case_match_to_0)  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAppStream)  #131 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def stateless(stream: T.Any) -> T.Any:  #145 (line in Coconut source)
    """
    stateless :: Functor m => ResponseStream event m (Value VALID) -> m GQLResponse
    """  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _coconut_lambda_1(found: Result[T.Any, T.Any]):  #150 (line in Coconut source)
        return _coconut_tail_call_of(renderResponse)(found.__fmap__(_coconut.operator.itemgetter((1))))  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #149 (line in Coconut source)
        lambda: {"Result": lambda: Result, "T": lambda: T})  #150 (line in Coconut source)



    return _coconut_tail_call_of(fmap)((_coconut_lambda_1),  #149 (line in Coconut source)
        stream)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateless)  #145 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def runApp(app: App, request: T.Any) -> T.Any:  #155 (line in Coconut source)
    """
    runApp :: (MapAPI a b, Monad m) => App e m -> a -> m b
    -- answers a GQLRequest with a GQLResponse, or JSON, as bytes or a str,
    --  with the same
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(mapAPI)(_coconut_base_compose(_coconut_partial(runAppStream, app), (stateless, 0, False)), request)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runApp)  #155 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def mapAPI(api: _coconut.typing.Callable[[GQLRequest], T.Any], request: _coconut.typing.Union[GQLRequest, str, bytes]) -> T.Any:  #164 (line in Coconut source)
        """
    mapAPI :: (MapAPI a b, Applicative m) => (GQLRequest -> m GQLResponse) -> a -> m b
    """  #164 (line in Coconut source)

        if (isinstance)(request, GQLRequest):  #169 (line in Coconut source)
            return api(request)  #169 (line in Coconut source)
        if (_coconut.isinstance)(request, bytes):  #170 (line in Coconut source)
            return either(  #170 (line in Coconut source)
                lambda err: pure(  #171 (line in Coconut source)
                    ("Bad Request. Could not decode Request body: " + err).encode("utf-8")),  #172 (line in Coconut source)
                _coconut_base_compose(api, (_coconut_partial(fmap, encode), 0, False)),  #174 (line in Coconut source)
                eitherDecode(GQLRequest, request))  #175 (line in Coconut source)
        return fmap(  #177 (line in Coconut source)
            ((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")), mapAPI(api, request.encode("utf-8")))  #178 (line in Coconut source)


else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('0 api, request', {"api": '_coconut.typing.Callable[[GQLRequest], T.Any]', "request": '_coconut.typing.Union[GQLRequest, str, bytes]', "return": 'T.Any'})  #164 (line in Coconut source)
    def mapAPI(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """
    mapAPI :: (MapAPI a b, Applicative m) => (GQLRequest -> m GQLResponse) -> a -> m b
    """  #164 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #164 (line in Coconut source)
        if not _coconut_match_check_2:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("request" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #169 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("request")  #169 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_match_temp_17  #169 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_18  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_2 = True  #169 (line in Coconut source)
            if _coconut_match_check_2:  #169 (line in Coconut source)
                api = _coconut_match_set_name_api  #169 (line in Coconut source)
                request = _coconut_match_set_name_request  #169 (line in Coconut source)
                if (isinstance)(request, GQLRequest):  #169 (line in Coconut source)

                    return _coconut_tail_call_of(api)(request)  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut_match_check_2 = False  #169 (line in Coconut source)

        if not _coconut_match_check_2:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("request" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #170 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("request")  #170 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_match_temp_19  #170 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_20  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_match_check_2:  #170 (line in Coconut source)
                api = _coconut_match_set_name_api  #170 (line in Coconut source)
                request = _coconut_match_set_name_request  #170 (line in Coconut source)
                if (_coconut.isinstance)(request, bytes):  #170 (line in Coconut source)

                    return _coconut_tail_call_of(either)(  #170 (line in Coconut source)
                        lambda err: pure(  #171 (line in Coconut source)
                            ("Bad Request. Could not decode Request body: " + err).encode("utf-8")),  #172 (line in Coconut source)
                        _coconut_base_compose(api, (_coconut_partial(fmap, encode), 0, False)),  #174 (line in Coconut source)
                        eitherDecode(GQLRequest, request))  #175 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_2 = False  #170 (line in Coconut source)

        if not _coconut_match_check_2:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("request" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #177 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("request")  #177 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_match_temp_21  #177 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_22  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                api = _coconut_match_set_name_api  #177 (line in Coconut source)
                request = _coconut_match_set_name_request  #177 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(  #177 (line in Coconut source)
                    ((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")), mapAPI(api, request.encode("utf-8")))  #178 (line in Coconut source)



        if _coconut_match_check_2 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapAPI', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)




if TYPE_CHECKING:  #182 (line in Coconut source)
    def mapApp(func: _coconut.typing.Callable[[AppData], AppData], app: App) -> App:  #182 (line in Coconut source)

        if _coconut.isinstance(app, RunnableApp):  #184 (line in Coconut source)
            _coconut_case_app_0 = app.app  #184 (line in Coconut source)
            return RunnableApp(func(_coconut_case_app_0))  #184 (line in Coconut source)
        return app  #185 (line in Coconut source)


else:  #182 (line in Coconut source)
    @_coconut_match_params('0 func, app', {"func": '_coconut.typing.Callable[[AppData], AppData]', "app": 'App', "return": 'App'})  #182 (line in Coconut source)
    def mapApp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        if not _coconut_match_check_3:  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #184 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #184 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, RunnableApp):  #184 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is RunnableApp and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, RunnableApp, 'RunnableApp', 1)  #184 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_app = _coconut_match_temp_24[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)
                func = _coconut_match_set_name_func  #184 (line in Coconut source)
                app = _coconut_match_set_name_app  #184 (line in Coconut source)

                return RunnableApp(func(app))  #184 (line in Coconut source)

        if not _coconut_match_check_3:  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("app" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("app")  #185 (line in Coconut source)
                _coconut_match_set_name_app = _coconut_match_temp_25  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_3 = True  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)
                app = _coconut_match_set_name_app  #185 (line in Coconut source)

                return app  #185 (line in Coconut source)



        if _coconut_match_check_3 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapApp', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




@_coconut_tco  #188 (line in Coconut source)
def withDebugger(app: App) -> App:  #188 (line in Coconut source)
    """
    withDebugger :: App e m -> App e m
    -- errors say everything about where they are
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(mapApp)(lambda x: x._replace(appConfig=x.appConfig._replace(debug=True)), app)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDebugger)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def disableIntrospection(app: App) -> App:  #196 (line in Coconut source)
    """
    disableIntrospection :: App e m -> App e m
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(mapApp)(lambda x: x._replace(appConfig=x.appConfig._replace(introspection=False)), app)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disableIntrospection)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def withConstraint(constraint: APIConstraint, app: App) -> App:  #203 (line in Coconut source)
    """
    withConstraint :: APIConstraint -> App e m -> App e m
    -- operations for which it's a Left are refused
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(mapApp)(lambda x: x._replace(constraints=[constraint, *x.constraints]), app)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConstraint)  #203 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def eitherSchema(app: App) -> Either[_coconut.typing.Sequence[GQLError], str]:  #211 (line in Coconut source)
        """
    eitherSchema :: App event m -> Either [GQLError] ByteString
    """  #211 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #211 (line in Coconut source)
            if _coconut.isinstance(app, RunnableApp) or _coconut.isinstance(app, FailApp):  #211 (line in Coconut source)
                pass  #211 (line in Coconut source)
            else:  #211 (line in Coconut source)
                _coconut.match_must_be_total(app)  #211 (line in Coconut source)
        if _coconut.isinstance(app, RunnableApp):  #216 (line in Coconut source)
            _coconut_case_app_1 = app.app  #216 (line in Coconut source)
            return Right(render(_coconut_case_app_1.appSchema))  #216 (line in Coconut source)
        if _coconut.isinstance(app, FailApp):  #217 (line in Coconut source)
            errors = app.appErrors  #217 (line in Coconut source)
            return Left(errors)  #217 (line in Coconut source)


        raise _coconut.NotImplementedError  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('1 app', {"app": 'App', "return": 'Either[_coconut.typing.Sequence[GQLError], str]'})  #211 (line in Coconut source)
    def eitherSchema(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """
    eitherSchema :: App event m -> Either [GQLError] ByteString
    """  #211 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_4:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1:  #216 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, RunnableApp):  #216 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is RunnableApp and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, RunnableApp, 'RunnableApp', 1)  #216 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_app = _coconut_match_temp_27[0]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_4 = True  #216 (line in Coconut source)
            if _coconut_match_check_4:  #216 (line in Coconut source)
                app = _coconut_match_set_name_app  #216 (line in Coconut source)

                return _coconut_tail_call_of(Right)(render(app.appSchema))  #216 (line in Coconut source)

        if not _coconut_match_check_4:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, FailApp):  #217 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is FailApp and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, FailApp, 'FailApp', 1)  #217 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #217 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_29[0]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_4 = True  #217 (line in Coconut source)
            if _coconut_match_check_4:  #217 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #217 (line in Coconut source)

                return _coconut_tail_call_of(Left)(errors)  #217 (line in Coconut source)



        if _coconut_match_check_4 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherSchema', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




__all__ = [  #220 (line in Coconut source)
    "APIConstraint",  #221 (line in Coconut source)
    "App",  #222 (line in Coconut source)
    "AppData",  #223 (line in Coconut source)
    "disableIntrospection",  #224 (line in Coconut source)
    "eitherSchema",  #225 (line in Coconut source)
    "FailApp",  #226 (line in Coconut source)
    "mapAPI",  #227 (line in Coconut source)
    "mapApp",  #228 (line in Coconut source)
    "mkApp",  #229 (line in Coconut source)
    "queryFields",  #230 (line in Coconut source)
    "runApp",  #231 (line in Coconut source)
    "runAppStream",  #232 (line in Coconut source)
    "RunnableApp",  #233 (line in Coconut source)
    "stateless",  #234 (line in Coconut source)
    "withConstraint",  #235 (line in Coconut source)
    "withDebugger"]  #236 (line in Coconut source)
