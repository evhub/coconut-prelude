#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbee04c5b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Core/Json.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Json: JSON in requests and responses. What reads a request's body
takes the type to read it as:

    @do
    async def postTodosR() -> Handler[Value]:
        todo = await requireCheckJsonBody(Todo)
        ...
        return returnJson(todo)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import either  #16 (line in Coconut source)
from prelude.Data.Aeson import Array  #17 (line in Coconut source)
from prelude.Data.Aeson import Error  #17 (line in Coconut source)
from prelude.Data.Aeson import Result  #17 (line in Coconut source)
from prelude.Data.Aeson import Success  #17 (line in Coconut source)
from prelude.Data.Aeson import Value  #17 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #17 (line in Coconut source)
from prelude.Data.Aeson import field  #17 (line in Coconut source)
from prelude.Data.Aeson import object  #17 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #28 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #30 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #31 (line in Coconut source)
from prelude.typevars import TypeForm  #32 (line in Coconut source)
from prelude.Yesod.Core.Class.Yesod import defaultLayout  #33 (line in Coconut source)
from prelude.Yesod.Core.Content import simpleContentType  #34 (line in Coconut source)
from prelude.Yesod.Core.Handler import getRequest  #35 (line in Coconut source)
from prelude.Yesod.Core.Handler import invalidArgs  #35 (line in Coconut source)
from prelude.Yesod.Core.Handler import lookupHeader  #35 (line in Coconut source)
from prelude.Yesod.Core.Handler import provideRep  #35 (line in Coconut source)
from prelude.Yesod.Core.Handler import rawRequestBody  #35 (line in Coconut source)
from prelude.Yesod.Core.Handler import redirect  #35 (line in Coconut source)
from prelude.Yesod.Core.Handler import selectRep  #35 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #44 (line in Coconut source)
from prelude.Yesod.Core.Types import TypedContent  #44 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #44 (line in Coconut source)
from prelude.Yesod.Core.Types import inHandler  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def defaultLayoutJson(  #47 (line in Coconut source)
    widget: WidgetFor[T.Any, T.Any],  #48 (line in Coconut source)
    json: HandlerFor[T.Any, T.Any]  #49 (line in Coconut source)
    ) -> HandlerFor[T.Any, TypedContent]:  #50 (line in Coconut source)
    """
    defaultLayoutJson :: (Yesod site, ToJSON a) => WidgetFor site () -> HandlerFor site a -> HandlerFor site TypedContent
    -- a page, or JSON for clients that would rather have that
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(selectRep)(  #55 (line in Coconut source)
        provideRep(Html, defaultLayout(widget)),  #56 (line in Coconut source)
        provideRep(Value, HandlerFor.resolve(json).__fmap__(toJSON)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultLayoutJson)  #47 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def returnJson(x: T.Any) -> HandlerFor[T.Any, Value]:  #61 (line in Coconut source)
    """
    returnJson :: (Monad m, ToJSON a) => a -> m Value
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(pure)(toJSON(x))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returnJson)  #61 (line in Coconut source)


jsonToRepJson = returnJson  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def provideJson(x: T.Any) -> T.Any:  #71 (line in Coconut source)
    """
    provideJson :: (Monad m, ToJSON a) => a -> Writer (Endo [ProvidedRep m]) ()
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(provideRep)(Value, returnJson(x))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(provideJson)  #71 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #79 (line in Coconut source)

@inHandler  #78 (line in Coconut source)
@_coconut_tco  #79 (line in Coconut source)
@_coconut_lazy_annotated  #79 (line in Coconut source)
def parseInsecureJsonBody(tp: TypeForm[_coconut_typevar_A_0]) -> HandlerFor[T.Any, Result[_coconut_typevar_A_0]]:  #79 (line in Coconut source)
    """
    parseInsecureJsonBody :: (MonadHandler m, FromJSON a) => m (Result a)
    -- whatever type the request says that its body is, so a form on another
    --  site can also send it
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(runConduit((_coconut_op_U2e_U7c)(rawRequestBody, sinkList)).__fmap__)(  #85 (line in Coconut source)
        lambda chunks: either(  #86 (line in Coconut source)
            Error, Success, T.cast(T.Any, eitherDecode(tp, b"".join(chunks)))))  #87 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #94 (line in Coconut source)

@inHandler  #92 (line in Coconut source)
@do  #93 (line in Coconut source)
@_coconut_lazy_annotated  #94 (line in Coconut source)
async def parseCheckJsonBody(tp: TypeForm[_coconut_typevar_A_1]) -> HandlerFor[T.Any, Result[_coconut_typevar_A_1]]:  #94 (line in Coconut source)
    """
    parseCheckJsonBody :: (MonadHandler m, FromJSON a) => m (Result a)
    -- only if the request says that it has JSON
    """  #98 (line in Coconut source)
    found = await lookupHeader("content-type")  #99 (line in Coconut source)
    return (  #100 (line in Coconut source)
        parseInsecureJsonBody(tp)  #101 (line in Coconut source)
        if _is_json(found)  #102 (line in Coconut source)
        else pure(Error(f"Non-JSON content type: {found!r}")))  #103 (line in Coconut source)



def _is_json(found: Maybe[bytes]) -> bool:  #107 (line in Coconut source)
    return found.__fmap__(contentTypeHeaderIsJson) == Just(True)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_json)  #107 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _required(result: Result[T.Any]) -> HandlerFor[T.Any, T.Any]:  #111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #111 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Error, 1)[0] or Error) or _coconut.isinstance(result, _coconut.unhandled_data_type(Success, 1)[0] or Success):  #111 (line in Coconut source)
                pass  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(result)  #111 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Error, 'Error', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Success, 'Success', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if _coconut.isinstance(result, Error):  #113 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(Error)(result))[0]  #113 (line in Coconut source)
            return invalidArgs([msg,])  #113 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #114 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Success)(result))[0]  #114 (line in Coconut source)
            return pure(x)  #114 (line in Coconut source)


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Result[T.Any]', "return": 'HandlerFor[T.Any, T.Any]'})  #111 (line in Coconut source)
    def _required(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #113 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Error, 'Error', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_1[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #113 (line in Coconut source)
                        _coconut_match_check_0 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Error, 'Error', 1, ())  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #113 (line in Coconut source)

                return _coconut_tail_call_of(invalidArgs)([msg,])  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #114 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Success, 'Success', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #114 (line in Coconut source)
                        _coconut_match_check_0 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Success, 'Success', 1, ())  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #114 (line in Coconut source)



        if not _coconut_match_check_0:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _required', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #111 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def requireInsecureJsonBody(tp: TypeForm[_coconut_typevar_A_2]) -> HandlerFor[T.Any, _coconut_typevar_A_2]:  #117 (line in Coconut source)
    """
    requireInsecureJsonBody :: (MonadHandler m, FromJSON a) => m a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, parseInsecureJsonBody(tp)), _required)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireInsecureJsonBody)  #117 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def requireCheckJsonBody(tp: TypeForm[_coconut_typevar_A_3]) -> HandlerFor[T.Any, _coconut_typevar_A_3]:  #124 (line in Coconut source)
    """
    requireCheckJsonBody :: (MonadHandler m, FromJSON a) => m a
    -- with a response of invalidArgs if the body isn't what it should be
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, parseCheckJsonBody(tp)), _required)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireCheckJsonBody)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def array(xs: _coconut.typing.Iterable[T.Any]) -> Value:  #132 (line in Coconut source)
    """
    array :: ToJSON a => [a] -> Value
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(Array)(tuple(map(toJSON, xs)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def jsonOrRedirect(route: T.Any, x: T.Any) -> HandlerFor[T.Any, Value]:  #139 (line in Coconut source)
    """
    jsonOrRedirect :: (MonadHandler m, ToJSON a) => Route (HandlerSite m) -> a -> m Value
    -- JSON if the client would rather have that, or else a redirect
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, acceptsJson),  #144 (line in Coconut source)
        (lambda wanted: returnJson(x) if wanted else redirect(route)))  #145 (line in Coconut source)


#: acceptsJson :: MonadHandler m => m Bool
#: -- whether JSON is what the client would like the most
if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonOrRedirect)  #139 (line in Coconut source)


acceptsJson: HandlerFor[T.Any, bool] = getRequest.__fmap__(  #151 (line in Coconut source)
    lambda req: any(map(contentTypeHeaderIsJson, req.reqAccept[:1])))  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


def contentTypeHeaderIsJson(content_type: bytes) -> bool:  #156 (line in Coconut source)
    """
    contentTypeHeaderIsJson :: ByteString -> Bool
    """  #159 (line in Coconut source)
    return simpleContentType(content_type) == b"application/json"  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contentTypeHeaderIsJson)  #156 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "acceptsJson",  #164 (line in Coconut source)
    "array",  #165 (line in Coconut source)
    "contentTypeHeaderIsJson",  #166 (line in Coconut source)
    "defaultLayoutJson",  #167 (line in Coconut source)
    "field",  #168 (line in Coconut source)
    "jsonOrRedirect",  #169 (line in Coconut source)
    "jsonToRepJson",  #170 (line in Coconut source)
    "object",  #171 (line in Coconut source)
    "parseCheckJsonBody",  #172 (line in Coconut source)
    "parseInsecureJsonBody",  #173 (line in Coconut source)
    "provideJson",  #174 (line in Coconut source)
    "requireCheckJsonBody",  #175 (line in Coconut source)
    "requireInsecureJsonBody",  #176 (line in Coconut source)
    "returnJson",  #177 (line in Coconut source)
    "toJSON",  #178 (line in Coconut source)
    "Value"]  #179 (line in Coconut source)
