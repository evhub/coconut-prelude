#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x618dc5c3

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Yesod/Core/Class/Dispatch.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Class.Dispatch: what runs a site's handlers, or a subsite's.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.instances import method  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #9 (line in Coconut source)
from prelude.Yesod.Core.Content import toTypedContent  #10 (line in Coconut source)
from prelude.Yesod.Core.Handler import sendWaiApplication  #11 (line in Coconut source)
from prelude.Yesod.Core.Types import SubHandlerFor  #12 (line in Coconut source)
from prelude.Yesod.Core.Types import WaiSubsite  #12 (line in Coconut source)
from prelude.Yesod.Core.Types import WaiSubsiteWithAuth  #12 (line in Coconut source)
from prelude.Yesod.Core.Types import WaiSubsiteWithAuthRoute  #12 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRunnerEnv  #12 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodSubRunnerEnv  #12 (line in Coconut source)
from prelude.Yesod.Core.Types import handlerFor  #12 (line in Coconut source)
from prelude.Yesod.Core.Types import runSubHandlerFor  #12 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def yesodDispatch(env: YesodRunnerEnv) -> Application:  #24 (line in Coconut source)
    """
    yesodDispatch :: YesodDispatch site => YesodRunnerEnv site -> Application
    -- the __yesodDispatch__ method, which @mkYesodDispatch adds
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(method(env.yreSite, "__yesodDispatch__"))(env)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yesodDispatch)  #24 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def yesodSubDispatch(env: YesodSubRunnerEnv) -> Application:  #32 (line in Coconut source)
        """
    yesodSubDispatch :: YesodSubDispatch sub master => YesodSubRunnerEnv sub master -> Application
    -- the __yesodSubDispatch__ method, which @mkYesodSubDispatch adds
    """  #32 (line in Coconut source)

        if (isinstance)(env.ysreSub, WaiSubsite):  #38 (line in Coconut source)
            return env.ysreSub.runWaiSubsite  #38 (line in Coconut source)
        _coconut_case_env_0 = _coconut_sentinel  #39 (line in Coconut source)
        if (isinstance)(_coconut_case_env_0.ysreSub, WaiSubsiteWithAuth):  #39 (line in Coconut source)
            return T.cast(  #40 (line in Coconut source)
                T.Any,  #41 (line in Coconut source)
                lambda req, respond: _coconut_case_env_0.ysreParentRunner(  #42 (line in Coconut source)
                    sendWaiApplication(_coconut_case_env_0.ysreSub.runWaiSubsiteWithAuth),  #43 (line in Coconut source)
                    _coconut_case_env_0.ysreParentEnv,  #44 (line in Coconut source)
                    Just(_coconut_case_env_0.ysreToParentRoute(WaiSubsiteWithAuthRoute(req.pathInfo, [])))  #45 (line in Coconut source)
                )(req, respond))  #46 (line in Coconut source)
        _coconut_case_env_1 = _coconut_sentinel  #48 (line in Coconut source)
        return method(_coconut_case_env_1.ysreSub, "__yesodSubDispatch__")(_coconut_case_env_1)  #48 (line in Coconut source)


else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 env', {"env": 'YesodSubRunnerEnv', "return": 'Application'})  #32 (line in Coconut source)
    def yesodSubDispatch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    yesodSubDispatch :: YesodSubDispatch sub master => YesodSubRunnerEnv sub master -> Application
    -- the __yesodSubDispatch__ method, which @mkYesodSubDispatch adds
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #38 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_0  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                env = _coconut_match_set_name_env  #38 (line in Coconut source)
                if (isinstance)(env.ysreSub, WaiSubsite):  #38 (line in Coconut source)

                    return env.ysreSub.runWaiSubsite  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #39 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_1  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                env = _coconut_match_set_name_env  #39 (line in Coconut source)
                if (isinstance)(env.ysreSub, WaiSubsiteWithAuth):  #39 (line in Coconut source)

                    return T.cast(  #40 (line in Coconut source)
                        T.Any,  #41 (line in Coconut source)
                        lambda req, respond: env.ysreParentRunner(  #42 (line in Coconut source)
                            sendWaiApplication(env.ysreSub.runWaiSubsiteWithAuth),  #43 (line in Coconut source)
                            env.ysreParentEnv,  #44 (line in Coconut source)
                            Just(env.ysreToParentRoute(WaiSubsiteWithAuthRoute(req.pathInfo, [])))  #45 (line in Coconut source)
                        )(req, respond))  #46 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #48 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_2  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                env = _coconut_match_set_name_env  #48 (line in Coconut source)

                return _coconut_tail_call_of(method(env.ysreSub, "__yesodSubDispatch__"))(env)  #48 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def yesodSubDispatch', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




@_coconut_tco  #51 (line in Coconut source)
def subHelper(  #51 (line in Coconut source)
    handler: SubHandlerFor[T.Any, T.Any, T.Any],  #52 (line in Coconut source)
    env: YesodSubRunnerEnv,  #53 (line in Coconut source)
    route: Maybe[T.Any]  #54 (line in Coconut source)
    ) -> Application:  #55 (line in Coconut source)
    """
    subHelper ::
        ToTypedContent content
        => SubHandlerFor child master content -> YesodSubRunnerEnv child master -> Maybe (Route child)
        -> Application
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(env.ysreParentRunner)(  #62 (line in Coconut source)
        handlerFor(lambda hd: runSubHandlerFor(  #63 (line in Coconut source)
            handler,  #64 (line in Coconut source)
            hd._replace(  #65 (line in Coconut source)
                handlerEnv=hd.handlerEnv._replace(  #66 (line in Coconut source)
                    rheRoute=route,  #67 (line in Coconut source)
                    rheChild=env.ysreSub,  #68 (line in Coconut source)
                    rheRouteToMaster=env.ysreToParentRoute))  #69 (line in Coconut source)
        )).__fmap__(toTypedContent),  #72 (line in Coconut source)
        env.ysreParentEnv,  #73 (line in Coconut source)
        route.__fmap__(env.ysreToParentRoute))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subHelper)  #51 (line in Coconut source)


__all__ = [  #78 (line in Coconut source)
    "subHelper",  #79 (line in Coconut source)
    "yesodDispatch",  #80 (line in Coconut source)
    "yesodSubDispatch"]  #81 (line in Coconut source)
