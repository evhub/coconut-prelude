#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea5b3cc2

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Yesod/Core/Internal/LiteApp.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Internal.LiteApp: small sites, made of handlers and where they are
rather than of a type of routes:

    app = liteApp(
        onMethod(b"GET", dispatchTo(pure("Hello!"))),
        onStatic("add", withDynamic(int, x => withDynamic(int, y => (
            dispatchTo(pure(str(x + y)))
        )))),
    )
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import alt  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #17 (line in Coconut source)
from prelude.Web.PathPieces import fromPathMultiPiece  #18 (line in Coconut source)
from prelude.Web.PathPieces import fromPathPiece  #18 (line in Coconut source)
from prelude.Yesod.Core.Class.Yesod import Yesod  #19 (line in Coconut source)
from prelude.Yesod.Core.Handler import notFound  #20 (line in Coconut source)
from prelude.Yesod.Core.Internal.Run import yesodRunner  #21 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #22 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #22 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRunnerEnv  #22 (line in Coconut source)


class LiteAppRoute(_coconut.NamedTuple("LiteAppRoute", [("pieces", '_coconut.typing.Sequence[str]')])):  #25 (line in Coconut source)
    """
    data Route LiteApp = LiteAppRoute [Text]
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('pieces',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        pieces: _coconut.typing.Sequence[str]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pieces,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __renderRoute__(self) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]]):  #29 (line in Coconut source)
        return (self.pieces, [])  #29 (line in Coconut source)


    def __routeAttrs__(self) -> T.AbstractSet[str]:  #31 (line in Coconut source)
        return frozenset()  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __parseRoute__(path: (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])) -> Maybe[LiteAppRoute]:  #34 (line in Coconut source)
        return _coconut_tail_call_of(Just)(LiteAppRoute(path[0]))  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pieces',))  #35 (line in Coconut source)

class LiteApp(_coconut.NamedTuple("LiteApp", [("unLiteApp", '_coconut.typing.Callable[[bytes, _coconut.typing.Sequence[str]], Maybe[HandlerFor[T.Any, T.Any]]]')]),  #38 (line in Coconut source)
    Yesod):  #40 (line in Coconut source)
    """
    newtype LiteApp = LiteApp
        { unLiteApp :: Method -> [Text] -> Maybe (LiteHandler TypedContent) }
    -- the handler for a method and a path's pieces. LiteApps are Monoids,
    --  whose first one that has a handler wins.
    """  #46 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('unLiteApp',)  #38 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        unLiteApp: _coconut.typing.Callable[[bytes, _coconut.typing.Sequence[str]], Maybe[HandlerFor[T.Any, T.Any]]]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unLiteApp,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #38 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #38 (line in Coconut source)
        __iter_getitem__ = None  #38 (line in Coconut source)

    def __mappend__(self, other: LiteApp) -> LiteApp:  #48 (line in Coconut source)
        return LiteApp(lambda m, ps: (alt)(self.unLiteApp(m, ps), other.unLiteApp(m, ps)))  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __mempty__() -> LiteApp:  #52 (line in Coconut source)
        return LiteApp(lambda _, _ps: nothing)  #52 (line in Coconut source)


    __routeType__ = LiteAppRoute  #54 (line in Coconut source)

    def __yesodDispatch__(self, env: YesodRunnerEnv) -> Application:  #56 (line in Coconut source)
        return T.cast(  #56 (line in Coconut source)
            T.Any,  #57 (line in Coconut source)
            lambda req, respond: yesodRunner(  #58 (line in Coconut source)
                _or_not_found(self.unLiteApp(req.requestMethod, req.pathInfo)),  #59 (line in Coconut source)
                env,  #60 (line in Coconut source)
                Just(LiteAppRoute(req.pathInfo))  #61 (line in Coconut source)
            )(req, respond))  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unLiteApp',))  #56 (line in Coconut source)

if TYPE_CHECKING:  #66 (line in Coconut source)
    def _or_not_found(found: Maybe[HandlerFor[T.Any, T.Any]]) -> HandlerFor[T.Any, T.Any]:  #66 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #66 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #66 (line in Coconut source)
                pass  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                _coconut.match_must_be_total(found)  #66 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #68 (line in Coconut source)
            handler = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #68 (line in Coconut source)
            return handler  #68 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #69 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #69 (line in Coconut source)
            return notFound  #69 (line in Coconut source)


        #: type LiteHandler = HandlerFor LiteApp
        raise _coconut.NotImplementedError  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[HandlerFor[T.Any, T.Any]]', "return": 'HandlerFor[T.Any, T.Any]'})  #66 (line in Coconut source)
    def _or_not_found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #68 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_1[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #68 (line in Coconut source)
                        _coconut_match_check_0 = None  #68 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #68 (line in Coconut source)

                return handler  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #69 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #69 (line in Coconut source)
                        _coconut_match_check_0 = None  #69 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)

                return notFound  #69 (line in Coconut source)




        if not _coconut_match_check_0:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_not_found', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #66 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    LiteHandler = _coconut.TypeAliasType("LiteHandler", 'HandlerFor[LiteApp, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    LiteHandler = _coconut_type_alias('LiteHandler', 'HandlerFor[LiteApp, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #73 (line in Coconut source)

#: type LiteWidget = WidgetFor LiteApp
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #75 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    LiteWidget = _coconut.TypeAliasType("LiteWidget", 'WidgetFor[LiteApp, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    LiteWidget = _coconut_type_alias('LiteWidget', 'WidgetFor[LiteApp, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #75 (line in Coconut source)



def liteApp(*apps: LiteApp) -> LiteApp:  #78 (line in Coconut source)
    """
    liteApp :: Writer LiteApp () -> LiteApp
    """  #81 (line in Coconut source)
    return reduce(lambda x, y: x.__mappend__(y), apps, LiteApp.__mempty__())  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liteApp)  #78 (line in Coconut source)


def dispatchTo(handler: LiteHandler[T.Any]) -> LiteApp:  #85 (line in Coconut source)
    """
    dispatchTo :: ToTypedContent a => LiteHandler a -> Writer LiteApp ()
    -- the handler for when nothing's left of the path
    """  #89 (line in Coconut source)
    return LiteApp(lambda _, pieces: nothing if pieces else Just(handler))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispatchTo)  #85 (line in Coconut source)


def onMethod(name: bytes, *apps: LiteApp) -> LiteApp:  #93 (line in Coconut source)
    """
    onMethod :: Method -> Writer LiteApp () -> Writer LiteApp ()
    """  #96 (line in Coconut source)
    _coconut_where_inner_0 = liteApp(*apps)  #98 (line in Coconut source)


    return LiteApp(lambda m, pieces: _coconut_where_inner_0.unLiteApp(m, pieces) if m == name else nothing)  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(onMethod)  #93 (line in Coconut source)


def onStatic(piece: str, *apps: LiteApp) -> LiteApp:  #101 (line in Coconut source)
    """
    onStatic :: Text -> Writer LiteApp () -> Writer LiteApp ()
    -- for paths that go on with a piece
    """  #105 (line in Coconut source)
    _coconut_where_inner_1 = liteApp(*apps)  #109 (line in Coconut source)


    return LiteApp(lambda m, pieces:  #106 (line in Coconut source)
        (_coconut_where_inner_1.unLiteApp(m, pieces[1:]) if pieces[:1] == [piece,] else nothing))  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(onStatic)  #101 (line in Coconut source)


def withDynamic(tp: T.Any, func: _coconut.typing.Callable[[T.Any], LiteApp]) -> LiteApp:  #112 (line in Coconut source)
    """
    withDynamic :: PathPiece p => (p -> Writer LiteApp ()) -> Writer LiteApp ()
    -- given the type of the next piece, and a function of it
    """  #116 (line in Coconut source)
    return LiteApp(lambda m, pieces: (  #117 (line in Coconut source)
        fromPathPiece(tp, pieces[0]).__bind__(  #118 (line in Coconut source)
            lambda x: func(x).unLiteApp(m, pieces[1:]))  #119 (line in Coconut source)
        if pieces  #121 (line in Coconut source)
        else nothing))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDynamic)  #112 (line in Coconut source)


def withDynamicMulti(tp: T.Any, func: _coconut.typing.Callable[[T.Any], LiteApp]) -> LiteApp:  #126 (line in Coconut source)
    """
    withDynamicMulti :: PathMultiPiece ps => (ps -> Writer LiteApp ()) -> Writer LiteApp ()
    -- for the whole rest of the path
    """  #130 (line in Coconut source)
    return LiteApp(lambda m, pieces: (  #131 (line in Coconut source)
        fromPathMultiPiece(tp, pieces).__bind__(lambda x: func(x).unLiteApp(m, []))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDynamicMulti)  #126 (line in Coconut source)


__all__ = [  #136 (line in Coconut source)
    "dispatchTo",  #137 (line in Coconut source)
    "LiteApp",  #138 (line in Coconut source)
    "liteApp",  #139 (line in Coconut source)
    "LiteAppRoute",  #140 (line in Coconut source)
    "LiteHandler",  #141 (line in Coconut source)
    "LiteWidget",  #142 (line in Coconut source)
    "onMethod",  #143 (line in Coconut source)
    "onStatic",  #144 (line in Coconut source)
    "withDynamic",  #145 (line in Coconut source)
    "withDynamicMulti"]  #146 (line in Coconut source)
