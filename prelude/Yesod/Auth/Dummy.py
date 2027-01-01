#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x44e6fcbc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Yesod/Auth/Dummy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Auth.Dummy: a plugin that lets anyone log in as anyone, by typing in who
they are. That's for while a site is being worked on, and nothing else!

    def __authPlugins__(self) -> AuthPlugin[] =
        [authDummy] if self.development else [authEmail]

It takes JSON too: {"ident": "ada"}.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Data.Aeson import Error  #16 (line in Coconut source)
from prelude.Data.Aeson import Result  #16 (line in Coconut source)
from prelude.Data.Aeson import Success  #16 (line in Coconut source)
from prelude.Data.Aeson import Value  #16 (line in Coconut source)
from prelude.Data.Aeson import field  #16 (line in Coconut source)
from prelude.Data.Aeson import withObject  #16 (line in Coconut source)
from prelude.Yesod.Auth import AnyAuthHandler  #17 (line in Coconut source)
from prelude.Yesod.Auth import AuthHandler  #17 (line in Coconut source)
from prelude.Yesod.Auth import AuthPlugin  #17 (line in Coconut source)
from prelude.Yesod.Auth import Creds  #17 (line in Coconut source)
from prelude.Yesod.Auth import setCredsRedirect  #17 (line in Coconut source)
from prelude.Yesod.Auth.Routes import AuthRoute  #24 (line in Coconut source)
from prelude.Yesod.Auth.Routes import PluginR  #24 (line in Coconut source)
from prelude.Yesod.Core import TypedContent  #25 (line in Coconut source)
from prelude.Yesod.Core import WidgetFor  #25 (line in Coconut source)
from prelude.Yesod.Core import defaultCsrfParamName  #25 (line in Coconut source)
from prelude.Yesod.Core import liftHandler  #25 (line in Coconut source)
from prelude.Yesod.Core import whamlet  #25 (line in Coconut source)
from prelude.Yesod.Core.Handler import getRequest  #32 (line in Coconut source)
from prelude.Yesod.Core.Handler import notFound  #32 (line in Coconut source)
from prelude.Yesod.Core.Json import parseCheckJsonBody  #33 (line in Coconut source)
from prelude.Yesod.Form import ireq  #34 (line in Coconut source)
from prelude.Yesod.Form import runInputPost  #34 (line in Coconut source)
from prelude.Yesod.Form import textField  #34 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def _ident(given: Result[Value]) -> Either[str, str]:  #37 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #37 (line in Coconut source)
            if _coconut.isinstance(given, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(given, _coconut.unhandled_data_type(Error, 1)[0] or Error):  #37 (line in Coconut source)
                pass  #37 (line in Coconut source)
            else:  #37 (line in Coconut source)
                _coconut.match_must_be_total(given)  #37 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Success, 'Success', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Error, 'Error', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        if _coconut.isinstance(given, Success):  #39 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(Success)(given))[0]  #39 (line in Coconut source)
            return withObject("Ident", lambda o: field(o, "ident", str), value)  #39 (line in Coconut source)
        if _coconut.isinstance(given, Error):  #40 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(Error)(given))[0]  #40 (line in Coconut source)
            return Left(msg)  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('1 given', {"given": 'Result[Value]', "return": 'Either[str, str]'})  #37 (line in Coconut source)
    def _ident(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #39 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Success, 'Success', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_1[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #39 (line in Coconut source)
                        _coconut_match_check_0 = None  #39 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Success, 'Success', 1, ())  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                value = _coconut_match_set_name_value  #39 (line in Coconut source)

                return _coconut_tail_call_of(withObject)("Ident", lambda o: field(o, "ident", str), value)  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #40 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Error, 'Error', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_3[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #40 (line in Coconut source)
                        _coconut_match_check_0 = None  #40 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Error, 'Error', 1, ())  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #40 (line in Coconut source)

                return _coconut_tail_call_of(Left)(msg)  #40 (line in Coconut source)



        if not _coconut_match_check_0:  #37 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ident', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #37 (line in Coconut source)




@do  #43 (line in Coconut source)
@_coconut_lazy_annotated  #44 (line in Coconut source)
async def _post() -> AuthHandler[TypedContent]:  #44 (line in Coconut source)
    found = _ident(await liftHandler(parseCheckJsonBody(Value)))  #45 (line in Coconut source)
    ident_ = (  #46 (line in Coconut source)
        found.x  #47 (line in Coconut source)
        if (isinstance)(found, Right)  #48 (line in Coconut source)
        else await liftHandler(runInputPost(ireq(textField, "ident"))))  #49 (line in Coconut source)
    return liftHandler(setCredsRedirect(Creds("dummy", ident_)))  #51 (line in Coconut source)



if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _dispatch(method: str, pieces: _coconut.typing.Sequence[str]) -> AnyAuthHandler[T.Any]:  #54 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #56 (line in Coconut source)
        _coconut_case_item_0 = pieces  #56 (line in Coconut source)
        if method == "POST" and _coconut.bool():  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #56 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #56 (line in Coconut source)
            return _post()  #56 (line in Coconut source)
        return notFound  #57 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('2 method, pieces', {"method": 'str', "pieces": '_coconut.typing.Sequence[str]', "return": 'AnyAuthHandler[T.Any]'})  #54 (line in Coconut source)
    def _dispatch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_1:  #56 (line in Coconut source)
            if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                if _coconut_match_args[0] == "POST":  #56 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 0):  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #56 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("POST", [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                return _coconut_tail_call_of(_post)()  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)

                return notFound  #57 (line in Coconut source)



        if _coconut_match_check_1 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dispatch', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




_LOGIN = """
$newline never
<form method="post" action="@{to_parent(url)}">
    $maybe t <- req.reqToken
        <input type=hidden name=#{defaultCsrfParamName} value=#{t}>
    Your new identifier is: #
    <input type="text" name="ident">
    <input type="submit" value="Dummy Login">
"""  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _login(to_parent: _coconut.typing.Callable[[AuthRoute], T.Any]) -> WidgetFor[T.Any, Unit]:  #71 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, getRequest), (lambda req: whamlet(  #72 (line in Coconut source)
        _LOGIN,  #73 (line in Coconut source)
        to_parent=to_parent,  #74 (line in Coconut source)
        url=PluginR("dummy", []),  #75 (line in Coconut source)
        req=req,  #76 (line in Coconut source)
        defaultCsrfParamName=defaultCsrfParamName)))  #77 (line in Coconut source)


#: authDummy :: YesodAuth m => AuthPlugin m
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_login)  #71 (line in Coconut source)


authDummy = AuthPlugin("dummy", _dispatch, _login)  #82 (line in Coconut source)


__all__ = ["authDummy",]  #85 (line in Coconut source)
