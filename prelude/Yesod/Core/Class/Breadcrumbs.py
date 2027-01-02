#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xece3b6e8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Yesod/Core/Class/Breadcrumbs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Class.Breadcrumbs: the pages that are above the current one. A site
says what each route's title is, and which route is above it:

    def __breadcrumb__(self, route) =
        match route:
            case HomeR() = pure(("Home", nothing))
            case BlogR(_) = pure(("Blog", Just(HomeR())))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.base.types import error  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.Yesod.Core.Handler import getCurrentRoute  #18 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #18 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #19 (line in Coconut source)
from prelude.Yesod.Core.Types import inHandler  #19 (line in Coconut source)


@inHandler  #22 (line in Coconut source)
@_coconut_tco  #23 (line in Coconut source)
@_coconut_lazy_annotated  #23 (line in Coconut source)
def breadcrumb(route: T.Any) -> HandlerFor[T.Any, (_coconut.typing.Tuple[str, Maybe[T.Any]])]:  #23 (line in Coconut source)
    """
    breadcrumb :: YesodBreadcrumbs site => Route site -> HandlerFor site (Text, Maybe (Route site))
    -- the site's __breadcrumb__ method
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, getYesod),  #28 (line in Coconut source)
        (lambda site: method(site, "__breadcrumb__")(route)))  #29 (line in Coconut source)



if TYPE_CHECKING:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def _above(found: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])], route: Maybe[T.Any]) -> HandlerFor[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]:  #33 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #33 (line in Coconut source)
            if _coconut.isinstance(route, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(route, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #33 (line in Coconut source)
                pass  #33 (line in Coconut source)
            else:  #33 (line in Coconut source)
                _coconut.match_must_be_total(route)  #33 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #38 (line in Coconut source)
        if _coconut.is_instance(route, _coconut_case_instance_0):  #38 (line in Coconut source)
            return pure(found)  #38 (line in Coconut source)
        _coconut_case_item_0 = route  #39 (line in Coconut source)
        if _coconut.bool():  #39 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #39 (line in Coconut source)
            _coconut_case_route_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #39 (line in Coconut source)
            if _coconut_case_route_0 in [seen for seen, _ in found]:  #39 (line in Coconut source)
                return error(f"yesod-core: infinite recursion in breadcrumbs at {show(_coconut_case_route_0)}")  #40 (line in Coconut source)
        if _coconut.isinstance(route, Just):  #41 (line in Coconut source)
            _coconut_case_route_1 = _coconut_sentinel  #41 (line in Coconut source)
            return (bind)(T.cast(T.Any, breadcrumb(_coconut_case_route_1)),  #41 (line in Coconut source)
                (lambda pair: _above([(_coconut_case_route_1, pair[0]), *found], pair[1])))  #42 (line in Coconut source)


        raise _coconut.NotImplementedError  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('2 found, route', {"found": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]', "route": 'Maybe[T.Any]', "return": 'HandlerFor[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]'})  #33 (line in Coconut source)
    def _above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        if not TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #33 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #38 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #38 (line in Coconut source)
                        _coconut_match_check_0 = None  #38 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                found = _coconut_match_set_name_found  #38 (line in Coconut source)

                return _coconut_tail_call_of(pure)(found)  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_route = _coconut_match_temp_0[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #39 (line in Coconut source)
                        _coconut_match_check_0 = None  #39 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                found = _coconut_match_set_name_found  #39 (line in Coconut source)
                route = _coconut_match_set_name_route  #39 (line in Coconut source)
                if route in [seen for seen, _ in found]:  #39 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"yesod-core: infinite recursion in breadcrumbs at {show(route)}")  #40 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[0]  #41 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #41 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_4 or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #41 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_route = _coconut_match_temp_5[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #41 (line in Coconut source)
                        _coconut_match_check_0 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                found = _coconut_match_set_name_found  #41 (line in Coconut source)
                route = _coconut_match_set_name_route  #41 (line in Coconut source)

                return _coconut_tail_call_of((bind))(T.cast(T.Any, breadcrumb(route)),  #41 (line in Coconut source)
                    (lambda pair: _above([(route, pair[0]), *found], pair[1])))  #42 (line in Coconut source)



        if not _coconut_match_check_0:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _above', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #33 (line in Coconut source)




@do  #46 (line in Coconut source)
@_coconut_lazy_annotated  #47 (line in Coconut source)
async def _crumbs_of(route: T.Any) -> HandlerFor[T.Any, (_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]])]:  #47 (line in Coconut source)
    title, above = await breadcrumb(route)  #48 (line in Coconut source)
    found = await _above([], above)  #49 (line in Coconut source)
    return pure((title, found))  #50 (line in Coconut source)


#: breadcrumbs :: (YesodBreadcrumbs site, Show (Route site), Eq (Route site)) => HandlerFor site (Text, [(Route site, Text)])
#: -- the title of the current route, and the routes above it with theirs, from
#: --  the topmost one

breadcrumbs: HandlerFor[T.Any, (_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]])] = (bind)(T.cast(  #56 (line in Coconut source)
    T.Any, getCurrentRoute),  #57 (line in Coconut source)
    _coconut_partial(maybe, pure(("Not found", [])), _crumbs_of))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


__all__ = [  #61 (line in Coconut source)
    "breadcrumb",  #62 (line in Coconut source)
    "breadcrumbs"]  #63 (line in Coconut source)
