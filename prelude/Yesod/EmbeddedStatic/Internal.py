#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5e4113d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/EmbeddedStatic/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.EmbeddedStatic.Internal: the subsite, and how it serves its entries.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import liftIO  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #11 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #12 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #14 (line in Coconut source)
from prelude.Network.HTTP.Types import status304  #14 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #14 (line in Coconut source)
from prelude.Network.Wai.Application.Static import staticApp  #15 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #16 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #16 (line in Coconut source)
from prelude.Network.Wai.Internal import responseBuilder  #16 (line in Coconut source)
from prelude.Network.Wai.Internal import responseLBS  #16 (line in Coconut source)
from prelude.Network.Wai.Internal import responseStatus  #16 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Embedded import EmbeddableEntry  #23 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Filesystem import defaultWebAppSettings  #24 (line in Coconut source)
from prelude.WaiAppStatic.Types import File  #25 (line in Coconut source)
from prelude.WaiAppStatic.Types import LookupResult  #25 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRFile  #25 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRNotFound  #25 (line in Coconut source)
from prelude.WaiAppStatic.Types import NoMaxAge  #25 (line in Coconut source)
from prelude.WaiAppStatic.Types import Pieces  #25 (line in Coconut source)
from prelude.WaiAppStatic.Types import StaticSettings  #25 (line in Coconut source)
from prelude.WaiAppStatic.Types import unsafeToPiece  #25 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #35 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #36 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodSubRunnerEnv  #36 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Types import Entry  #37 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Types import ExtraFiles  #37 (line in Coconut source)
from prelude.Yesod.Static import StaticFiles  #38 (line in Coconut source)
from prelude.Yesod.Static import base64md5  #38 (line in Coconut source)


class _coconut_union_EmbeddedStaticRoute(_coconut.union_base):  #41 (line in Coconut source)
    """
    data Route EmbeddedStatic = EmbeddedResourceR [Text] [(Text, Text)] | EmbeddedWidgetR Text
    -- an entry, or something that widgets made, such as a page's script
    """  #45 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EmbeddedResourceR], _coconut.typing.Type[EmbeddedWidgetR]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EmbeddedStaticRoute]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('EmbeddedResourceR', 'EmbeddedWidgetR')  #41 (line in Coconut source)

    if TYPE_CHECKING:  #50 (line in Coconut source)
        def __renderRoute__(self: EmbeddedStaticRoute) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]]):  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #50 (line in Coconut source)
                if _coconut.isinstance(self, EmbeddedResourceR) or _coconut.isinstance(self, EmbeddedWidgetR):  #50 (line in Coconut source)
                    pass  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #50 (line in Coconut source)
            if _coconut.isinstance(self, EmbeddedResourceR):  #52 (line in Coconut source)
                pieces = self.pieces  #52 (line in Coconut source)
                query = self.query  #52 (line in Coconut source)
                return (["res", *pieces], query)  #52 (line in Coconut source)
            if _coconut.isinstance(self, EmbeddedWidgetR):  #53 (line in Coconut source)
                name = self.name  #53 (line in Coconut source)
                return (["widget", name], [])  #53 (line in Coconut source)

            raise _coconut.NotImplementedError  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])'}, classdict=_coconut.locals())  #50 (line in Coconut source)
        def __renderRoute__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            if not _coconut_match_check_0:  #52 (line in Coconut source)
                if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, EmbeddedResourceR):  #52 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is EmbeddedResourceR and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, EmbeddedResourceR, 'EmbeddedResourceR', 2)  #52 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_pieces = _coconut_match_temp_1[0]  #52 (line in Coconut source)
                            _coconut_match_set_name_query = _coconut_match_temp_1[1]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    pieces = _coconut_match_set_name_pieces  #52 (line in Coconut source)
                    query = _coconut_match_set_name_query  #52 (line in Coconut source)

                    return (["res", *pieces], query)  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #53 (line in Coconut source)
                if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, EmbeddedWidgetR):  #53 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is EmbeddedWidgetR and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, EmbeddedWidgetR, 'EmbeddedWidgetR', 1)  #53 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    name = _coconut_match_set_name_name  #53 (line in Coconut source)

                    return (["widget", name], [])  #53 (line in Coconut source)


            if _coconut_match_check_0 is False:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __renderRoute__', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




    def __routeAttrs__(self: EmbeddedStaticRoute) -> T.AbstractSet[str]:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return frozenset()  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def __parseRoute__(path: (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])) -> Maybe[EmbeddedStaticRoute]:  #58 (line in Coconut source)
        _coconut_case_match_to_0 = ([*path[0],], path[1])  #59 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #60 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #60 (line in Coconut source)
            _coconut_match_set_name_pieces = _coconut.unmatched  #60 (line in Coconut source)
            _coconut_match_set_name_query = _coconut.unmatched  #60 (line in Coconut source)
            pieces = _coconut.unmatched  #60 (line in Coconut source)
            query = _coconut.unmatched  #60 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #60 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #60 (line in Coconut source)
            _coconut_match_set_name_query = _coconut_case_match_to_0[1]  #60 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_4) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0)):  #60 (line in Coconut source)
                _coconut_match_temp_5 = _coconut.list(_coconut_match_temp_4) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_4) is not _coconut.list else _coconut_match_temp_4  #60 (line in Coconut source)
                if (_coconut.len(_coconut_match_temp_5) >= 1) and (_coconut_match_temp_5[0] == "res"):  #60 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5[1:]  #60 (line in Coconut source)
                    _coconut_match_set_name_pieces = _coconut_match_temp_6  #60 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #60 (line in Coconut source)
        if _coconut_case_match_check_0:  #60 (line in Coconut source)
            pieces = _coconut_match_set_name_pieces  #60 (line in Coconut source)
            query = _coconut_match_set_name_query  #60 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types))):  #60 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (["res", *pieces], query)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #60 (line in Coconut source)
            return _coconut_tail_call_of(Just)(EmbeddedResourceR(pieces, query))  #60 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #61 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #61 (line in Coconut source)
                name = _coconut.unmatched  #61 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #61 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0[0]  #61 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[0] == "widget"):  #61 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_7[1]  #61 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_case_match_check_0:  #61 (line in Coconut source)
                name = _coconut_match_set_name_name  #61 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #61 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (["widget", name], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
                return _coconut_tail_call_of(Just)(EmbeddedWidgetR(name))  #61 (line in Coconut source)
        return nothing  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EmbeddedStaticRoute = _coconut.class_named(_coconut_py_str('EmbeddedStaticRoute'))(_coconut_union_EmbeddedStaticRoute)  #41 (line in Coconut source)
class EmbeddedResourceR(_coconut_union_EmbeddedStaticRoute, _coconut.NamedTuple("EmbeddedResourceR", [("pieces", '_coconut.typing.Sequence[str]'), ("query", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('pieces', 'query')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        pieces: _coconut.typing.Sequence[str]  #46 (line in Coconut source)
        query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pieces, query,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    def __new__(cls, pieces: _coconut.typing.Sequence[str], query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pieces, query))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #46 (line in Coconut source)
        _field_defaults = {"query": __new__.__defaults__[0]}  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pieces', 'query'))  #46 (line in Coconut source)
class EmbeddedWidgetR(_coconut_union_EmbeddedStaticRoute, _coconut.NamedTuple("EmbeddedWidgetR", [("name", 'str')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('name',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        name: str  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #47 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    EmbeddedStaticRoute: _coconut.typing.TypeAlias = EmbeddedResourceR | EmbeddedWidgetR  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_EmbeddedStaticRoute.__union_variants__ = (EmbeddedResourceR, EmbeddedWidgetR)  #41 (line in Coconut source)
    _coconut_union_EmbeddedStaticRoute.__union__ = _coconut_union_EmbeddedStaticRoute  #41 (line in Coconut source)
    EmbeddedStaticRoute = _coconut_union_EmbeddedStaticRoute  #41 (line in Coconut source)

_not_found: T.Any = responseLBS(status404, [], b"Not Found")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


class EmbeddedStatic(_coconut.NamedTuple("EmbeddedStatic", [("stApp", 'Application'), ("widgetFiles", 'IORef[T.Mapping[str, File]]'), ("files", 'StaticFiles[EmbeddedStaticRoute]')])):  #68 (line in Coconut source)
    """
    data EmbeddedStatic = EmbeddedStatic
        { stApp :: !Application
        , widgetFiles :: !(IORef (HashMap Text File))
        }
    -- the subsite, with the routes of its entries that have names, as
    --  site.files.js_jquery_js (in Haskell, those are variables of a module)
    """  #80 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('stApp', 'widgetFiles', 'files')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        stApp: Application  #68 (line in Coconut source)
        widgetFiles: IORef[T.Mapping[str, File]]  #68 (line in Coconut source)
        files: StaticFiles[EmbeddedStaticRoute]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stApp, widgetFiles, files,) = _coconut.data_field_getters(3)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    def __yesodSubDispatch__(self, _: YesodSubRunnerEnv) -> Application:  #82 (line in Coconut source)
        _coconut_where_widgets_0 = staticApp(widgetSettings(self))  #84 (line in Coconut source)

        @_coconut_tco  #86 (line in Coconut source)
        def _coconut_where_run_0(req: Request, respond: T.Any) -> T.Any:  #86 (line in Coconut source)
            _coconut_case_match_to_1 = [*req.pathInfo[:1],]  #87 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #88 (line in Coconut source)
            if not TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #88 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #88 (line in Coconut source)
                if TYPE_CHECKING:  #88 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #88 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #88 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1) and (_coconut_case_match_to_1[0] == "res"):  #88 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #88 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #88 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["res"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #88 (line in Coconut source)
                return _coconut_tail_call_of(self.stApp)(req, respond)  #88 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #89 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #89 (line in Coconut source)
                    if TYPE_CHECKING:  #89 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #89 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #89 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1) and (_coconut_case_match_to_1[0] == "widget"):  #89 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #89 (line in Coconut source)
                    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #89 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["widget"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #89 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_where_widgets_0)(req, respond)  #89 (line in Coconut source)
            return _coconut_tail_call_of(respond)(_not_found)  #90 (line in Coconut source)


        # Entries, once they're ready:


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_run_0, None, lambda: {"Request": lambda: Request, "T": lambda: T})  #86 (line in Coconut source)


        return T.cast(T.Any, _coconut_where_run_0)  #83 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stApp', 'widgetFiles', 'files'))  #90 (line in Coconut source)

class ComputedEntry(_coconut.NamedTuple("ComputedEntry", [("cName", 'Maybe[str]'), ("cStEntry", 'EmbeddableEntry'), ("cLink", 'EmbeddedStaticRoute')])):  #96 (line in Coconut source)
    """
    data ComputedEntry = ComputedEntry
        { cHaskellName :: Maybe Name
        , cStEntry :: EmbeddableEntry
        , cLink :: ExpQ
        }
    """  #107 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('cName', 'cStEntry', 'cLink')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        cName: Maybe[str]  #96 (line in Coconut source)
        cStEntry: EmbeddableEntry  #96 (line in Coconut source)
        cLink: EmbeddedStaticRoute  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cName, cStEntry, cLink,) = _coconut.data_field_getters(3)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cName', 'cStEntry', 'cLink'))  #96 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def devEmbed(entry: Entry) -> IO[ComputedEntry]:  #110 (line in Coconut source)
    """
    devEmbed :: Entry -> IO ComputedEntry
    -- made again for each request
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(ComputedEntry(  #115 (line in Coconut source)
        entry.ebName,  #116 (line in Coconut source)
        EmbeddableEntry(  #117 (line in Coconut source)
            "res/" + entry.ebLocation,  #118 (line in Coconut source)
            entry.ebMimeType,  #119 (line in Coconut source)
            Right(entry.ebDevelReload.__fmap__(  #120 (line in Coconut source)
                lambda contents: (base64md5(contents), contents)))),  #121 (line in Coconut source)
        EmbeddedResourceR(entry.ebLocation.split("/"), [])))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(devEmbed)  #110 (line in Coconut source)


@do  #128 (line in Coconut source)
@_coconut_lazy_annotated  #129 (line in Coconut source)
async def prodEmbed(entry: Entry) -> IO[ComputedEntry]:  #129 (line in Coconut source)
    """
    prodEmbed :: Entry -> IO ComputedEntry
    -- made once, now
    """  #133 (line in Coconut source)
    contents = await entry.ebProductionContent  #134 (line in Coconut source)
    etag = base64md5(contents)  #135 (line in Coconut source)
    return IO.__pure__(ComputedEntry(  #136 (line in Coconut source)
        entry.ebName,  #137 (line in Coconut source)
        EmbeddableEntry(  #138 (line in Coconut source)
            "res/" + entry.ebLocation, entry.ebMimeType, Left((etag, contents))),  #139 (line in Coconut source)
        EmbeddedResourceR(entry.ebLocation.split("/"), [("etag", etag),])))  #141 (line in Coconut source)


# Development:



@do  #148 (line in Coconut source)
@_coconut_lazy_annotated  #149 (line in Coconut source)
async def _try_extra_files(finders: _coconut.typing.Sequence[ExtraFiles], req: Request) -> IO[T.Any]:  #149 (line in Coconut source)
    """What the first of these to find something finds."""  #150 (line in Coconut source)
    if not finders:  #151 (line in Coconut source)
        return IO.__pure__(responseLBS(status404, [], b""))  #152 (line in Coconut source)
    _coconut_case_match_to_2 = await finders[0](req.pathInfo[1:])  #153 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #154 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #154 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #154 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #154 (line in Coconut source)
            _coconut_case_match_check_2 = True  #154 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #154 (line in Coconut source)
        return _try_extra_files(finders[1:], req)  #155 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #156 (line in Coconut source)
            _coconut_match_set_name_mime_type = _coconut.unmatched  #156 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut.unmatched  #156 (line in Coconut source)
            mime_type = _coconut.unmatched  #156 (line in Coconut source)
            contents = _coconut.unmatched  #156 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #156 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #156 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_temp_9[0]  #156 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #156 (line in Coconut source)
                    _coconut_match_set_name_mime_type = _coconut_match_temp_10[0]  #156 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_match_temp_10[1]  #156 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_2:  #156 (line in Coconut source)
            mime_type = _coconut_match_set_name_mime_type  #156 (line in Coconut source)
            contents = _coconut_match_set_name_contents  #156 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #156 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((mime_type, contents))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #156 (line in Coconut source)
            etag = base64md5(contents).encode()  #157 (line in Coconut source)
            headers = [("Content-Type", mime_type), ("ETag", etag)]  #158 (line in Coconut source)
            return IO.__pure__(  #159 (line in Coconut source)
                responseLBS(status304, headers, b"")  #160 (line in Coconut source)
                if (mk(b"If-None-Match"), etag) in req.requestHeaders  #161 (line in Coconut source)
                else responseLBS(status200, headers, contents))  #162 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #153 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #153 (line in Coconut source)
                _coconut.match_already_handled()  #153 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #153 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #153 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_2))[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #153 (line in Coconut source)
                    _coconut.match_already_handled()  #153 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #153 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #153 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #153 (line in Coconut source)


def develApp(settings: StaticSettings, extra: _coconut.typing.Sequence[ExtraFiles]) -> Application:  #166 (line in Coconut source)
    """
    develApp :: StaticSettings -> [[Text] -> IO (Maybe (MimeType, ByteString))] -> Application
    -- without telling browsers to keep anything
    """  #170 (line in Coconut source)
    _coconut_where_app_0 = staticApp(settings._replace(ssMaxAge=NoMaxAge()))  #172 (line in Coconut source)

    @_coconut_tco  #174 (line in Coconut source)
    def _coconut_where_run_1(req: Request, respond: T.Any) -> T.Any:  #174 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_app_0)(req,  #175 (line in Coconut source)
            lambda response: (  #176 (line in Coconut source)
                _try_extra_files(extra, req).__bind__(respond)  #177 (line in Coconut source)
                if responseStatus(response).statusCode == 404  #178 (line in Coconut source)
                else respond(response)))  #179 (line in Coconut source)


    # What widgets make:


    #: type AddStaticContent site = Text -> Text -> ByteString
    #:     -> HandlerFor site (Maybe (Either Text (Route site, [(Text, Text)])))
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_run_1, None, lambda: {"Request": lambda: Request, "T": lambda: T})  #174 (line in Coconut source)


    return T.cast(T.Any, _coconut_where_run_1)  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(develApp)  #166 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    AddStaticContent = _coconut.TypeAliasType("AddStaticContent", '(_coconut.typing.Callable[[str, str, bytes], HandlerFor[T.Any, Maybe[Either[str, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])]]]])')  # type: _coconut.typing.TypeAlias  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    AddStaticContent = _coconut_type_alias('AddStaticContent', '(_coconut.typing.Callable[[str, str, bytes], HandlerFor[T.Any, Maybe[Either[str, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])]]]])', _coconut.globals())  #189 (line in Coconut source)



def staticContentHelper(  #194 (line in Coconut source)
    getStatic: _coconut.typing.Callable[[T.Any], EmbeddedStatic],  #195 (line in Coconut source)
    toRoute: _coconut.typing.Callable[[EmbeddedStaticRoute], T.Any],  #196 (line in Coconut source)
    minify: _coconut.typing.Callable[[bytes], Either[T.Any, bytes]]  #197 (line in Coconut source)
    ) -> AddStaticContent:  #198 (line in Coconut source)
    """
    staticContentHelper ::
        (site -> EmbeddedStatic) -> (Route EmbeddedStatic -> Route site)
        -> (ByteString -> Either a ByteString) -> AddStaticContent site
    """  #203 (line in Coconut source)

    @do  #205 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "bytes": lambda: not TYPE_CHECKING and  #206 (line in Coconut source)
        bytes, "HandlerFor": lambda: not TYPE_CHECKING and  #209 (line in Coconut source)
        HandlerFor, "T": lambda: not TYPE_CHECKING and T, "Maybe": lambda: not TYPE_CHECKING and Maybe, "Either": lambda: not TYPE_CHECKING and Either, "_coconut": lambda: not TYPE_CHECKING and _coconut})  #210 (line in Coconut source)
    async def add(  #206 (line in Coconut source)
        extension: str,  #207 (line in Coconut source)
        _: str,  #208 (line in Coconut source)
        contents: bytes  #209 (line in Coconut source)
        ) -> HandlerFor[T.Any, Maybe[Either[str, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])]]]:  #210 (line in Coconut source)
        site = await getYesod  #211 (line in Coconut source)
        etag = base64md5(contents)  #212 (line in Coconut source)
        name = f"{etag}.{extension}"  #213 (line in Coconut source)
        _coconut_case_match_to_3 = (extension, minify(contents) if extension == "js" else None)  #214 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #215 (line in Coconut source)
            _coconut_match_set_name_minified = _coconut.unmatched  #215 (line in Coconut source)
            minified = _coconut.unmatched  #215 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2) and (_coconut_case_match_to_3[0] == "js"):  #215 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_case_match_to_3[1]  #215 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_11, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #215 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #215 (line in Coconut source)
                    _coconut_match_set_name_minified = _coconut_match_temp_12[0]  #215 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_3:  #215 (line in Coconut source)
            minified = _coconut_match_set_name_minified  #215 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #215 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ("js", Right(minified))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #215 (line in Coconut source)
            small = minified  #215 (line in Coconut source)
        else:  #216 (line in Coconut source)
            small = contents  #216 (line in Coconut source)
        file = File(  #217 (line in Coconut source)
            len(small),  #218 (line in Coconut source)
            lambda status, headers: responseBuilder(status, headers, byteString(small)),  #219 (line in Coconut source)
            unsafeToPiece(name),  #220 (line in Coconut source)
            IO.__pure__(Just(etag.encode())),  #221 (line in Coconut source)
            nothing)  #222 (line in Coconut source)
        await liftIO(atomicModifyIORef(  #224 (line in Coconut source)
            getStatic(site).widgetFiles,  #225 (line in Coconut source)
            lambda found: (found if name in found else frozendict({**found, name: file}), ())))  #226 (line in Coconut source)
        return HandlerFor.__pure__(Just(Right((toRoute(EmbeddedWidgetR(name)), []))))  #228 (line in Coconut source)


    return add  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticContentHelper)  #194 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def widgetSettings(site: EmbeddedStatic) -> StaticSettings:  #233 (line in Coconut source)
    """
    widgetSettings :: EmbeddedStatic -> StaticSettings
    """  #236 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def _coconut_where_found_in_0(files: T.Mapping[str, File], name: str) -> LookupResult:  #238 (line in Coconut source)
        if name in files:  #239 (line in Coconut source)
            return _coconut_tail_call_of(LRFile)(files[name])  #239 (line in Coconut source)
        return _coconut_tail_call_of(LRNotFound)()  #239 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_found_in_0, None, lambda: {"T": lambda: T, "str": lambda: str, "File": lambda: File, "LookupResult": lambda: LookupResult})  #238 (line in Coconut source)


    @_coconut_tco  #241 (line in Coconut source)
    def _coconut_where_lookup_file_0(pieces: Pieces) -> IO[LookupResult]:  #241 (line in Coconut source)
        _coconut_case_match_to_4 = [*pieces,]  #242 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #243 (line in Coconut source)
        if TYPE_CHECKING:  #243 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #243 (line in Coconut source)
            _coconut_match_set_name_piece = _coconut.unmatched  #243 (line in Coconut source)
            piece = _coconut.unmatched  #243 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #243 (line in Coconut source)
            _coconut_match_set_name_piece = _coconut_case_match_to_4[1]  #243 (line in Coconut source)
            _coconut_case_match_check_4 = True  #243 (line in Coconut source)
        if _coconut_case_match_check_4:  #243 (line in Coconut source)
            piece = _coconut_match_set_name_piece  #243 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #243 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [_, piece]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #243 (line in Coconut source)
            return _coconut_tail_call_of(readIORef(site.widgetFiles).__fmap__)(_coconut_complex_partial(_coconut_where_found_in_0, {1: piece.name}, 2, ()))  #244 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(LRNotFound())  #245 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_lookup_file_0, None, lambda: {"Pieces": lambda: Pieces, "IO": lambda: IO, "LookupResult": lambda: LookupResult})  #241 (line in Coconut source)


    return _coconut_tail_call_of(defaultWebAppSettings("")._replace)(ssLookupFile=_coconut_where_lookup_file_0)  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(widgetSettings)  #233 (line in Coconut source)


__all__ = [  #248 (line in Coconut source)
    "AddStaticContent",  #249 (line in Coconut source)
    "ComputedEntry",  #250 (line in Coconut source)
    "develApp",  #251 (line in Coconut source)
    "devEmbed",  #252 (line in Coconut source)
    "EmbeddedResourceR",  #253 (line in Coconut source)
    "EmbeddedStatic",  #254 (line in Coconut source)
    "EmbeddedStaticRoute",  #255 (line in Coconut source)
    "EmbeddedWidgetR",  #256 (line in Coconut source)
    "prodEmbed",  #257 (line in Coconut source)
    "staticContentHelper",  #258 (line in Coconut source)
    "widgetSettings"]  #259 (line in Coconut source)
