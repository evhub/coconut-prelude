#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x357c1176

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Data/Morpheus/App/Internal/Stitching.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.App.Internal.Stitching: joining the schemas and the resolvers of
several apps.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

from prelude.Control.Monad.Except import throwError  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import Resolver  #10 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import ResolverState  #10 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import asResolver  #10 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import given  #10 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import resolveAll  #10 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import rootFields  #10 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedNullResolver  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedObjectResolver  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolver  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolverResult  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolversValue  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ObjectTypeResolver  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import OperationResolvers  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResEnum  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResNull  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResObject  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResScalar  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResLazy  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResolverValue  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import RootResolverValue  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import asResolverValue  #13 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataObject  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataScalar  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Directives  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeContent  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import merged  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import internal  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import eachValue  #24 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #24 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #33 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def _joined(  #33 (line in Coconut source)
    these: T.Mapping[str, _coconut_typevar_X_0],  #34 (line in Coconut source)
    those: T.Mapping[str, _coconut_typevar_X_0],  #35 (line in Coconut source)
    join: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_X_0], GQLResult[_coconut_typevar_X_0]]  #36 (line in Coconut source)
    ) -> GQLResult[T.Mapping[str, _coconut_typevar_X_0]]:  #37 (line in Coconut source)
    """Both mappings, with what has a name in both joined."""  #38 (line in Coconut source)
    return _coconut_tail_call_of(eachValue)(lambda name: (  #39 (line in Coconut source)
        Success(those[name]) if name not in these  #40 (line in Coconut source)
        else Success(these[name]) if name not in those  #41 (line in Coconut source)
        else join(these[name], those[name]))  #42 (line in Coconut source)
        , {name: name for name in {**these, **those}})  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #33 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #46 (line in Coconut source)

def _equal_or(error: _coconut.typing.Callable[[_coconut_typevar_X_1], _coconut.typing.Union[GQLError, str]]) -> _coconut.typing.Callable[[_coconut_typevar_X_1, _coconut_typevar_X_1], GQLResult[_coconut_typevar_X_1]]:  #46 (line in Coconut source)
    return lambda x, y: Success(y) if x == y else failed(error(y))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_equal_or)  #46 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    _coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def _optional(join: _coconut.typing.Callable[[_coconut_typevar_X_2, _coconut_typevar_X_2], GQLResult[_coconut_typevar_X_2]], x: Maybe[_coconut_typevar_X_2], y: Maybe[_coconut_typevar_X_2]) -> GQLResult[Maybe[_coconut_typevar_X_2]]:  #50 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #50 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #50 (line in Coconut source)
                pass  #50 (line in Coconut source)
            elif _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #50 (line in Coconut source)
                _coconut.match_unhandled(x)  #50 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #50 (line in Coconut source)
                    pass  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                _coconut.match_unhandled(x)  #50 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #50 (line in Coconut source)
                    pass  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #50 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #52 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #52 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #52 (line in Coconut source)
            return join(_coconut_case_x_0, _coconut_case_y_0).__fmap__(Just)  #52 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #53 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #53 (line in Coconut source)
            return Success(_coconut_case_y_1)  #53 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #54 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_1):  #54 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #54 (line in Coconut source)
            return Success(_coconut_case_x_1)  #54 (line in Coconut source)


        raise _coconut.NotImplementedError  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('0 join, x, y')  #50 (line in Coconut source)
    def _optional(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("join" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_join = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #52 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #52 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #52 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #52 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                join = _coconut_match_set_name_join  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)
                y = _coconut_match_set_name_y  #52 (line in Coconut source)

                return _coconut_tail_call_of(join(x, y).__fmap__)(Just)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #53 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #53 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #53 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #53 (line in Coconut source)
                        _coconut_match_check_0 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                y = _coconut_match_set_name_y  #53 (line in Coconut source)

                return _coconut_tail_call_of(Success)(y)  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #54 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #54 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #54 (line in Coconut source)
                        _coconut_match_check_0 = None  #54 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Nothing, 'Nothing', 0, ())  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)

                return _coconut_tail_call_of(Success)(x)  #54 (line in Coconut source)



        if not _coconut_match_check_0:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _optional[X]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #50 (line in Coconut source)




@_coconut_tco  #57 (line in Coconut source)
def stitchSchemas(x: Schema, y: Schema) -> GQLResult[Schema]:  #57 (line in Coconut source)
    """
    stitch :: Schema s -> Schema s -> m (Schema s)
    """  #60 (line in Coconut source)
    _coconut_where_parts_0: _coconut.typing.Sequence[T.Any] = [  #62 (line in Coconut source)
        _joined(x.types, y.types, _stitch_types),  #63 (line in Coconut source)
        _stitch_operations(x.query, y.query),  #64 (line in Coconut source)
        _optional(_stitch_operations, x.mutation, y.mutation),  #65 (line in Coconut source)
        _optional(_stitch_operations, x.subscription, y.subscription),  #66 (line in Coconut source)
        _joined(  #67 (line in Coconut source)
            x.directiveDefinitions,  #68 (line in Coconut source)
            y.directiveDefinitions,  #69 (line in Coconut source)
            _equal_or(const("only directives with same structure can be merged")))]  #70 (line in Coconut source)


    return _coconut_tail_call_of(each(ident, _coconut_where_parts_0).__fmap__)(lambda found: Schema(*found))  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stitchSchemas)  #57 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _stitch_types(x: TypeDefinition, y: TypeDefinition) -> GQLResult[TypeDefinition]:  #75 (line in Coconut source)
    return _coconut_tail_call_of(_stitch_operations)(x, y)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stitch_types)  #75 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _stitch_operations(  #79 (line in Coconut source)
    x: TypeDefinition,  #80 (line in Coconut source)
    y: TypeDefinition  #81 (line in Coconut source)
    ) -> GQLResult[TypeDefinition]:  #82 (line in Coconut source)
    _coconut_where_parts_1: _coconut.typing.Sequence[T.Any] = [  #86 (line in Coconut source)
        _stitch_content(x.typeContent, y.typeContent),  #87 (line in Coconut source)
        _merge_directives(x.typeDirectives, y.typeDirectives)]  #88 (line in Coconut source)


    if TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(TypeDefinition(  #83 (line in Coconut source)
            x.typeName, content, _described(x.typeDescription, y.typeDescription), directives)) for  #84 (line in Coconut source)
            [content, directives] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #83 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_set_name_content = _coconut.unmatched  #83 (line in Coconut source)
                _coconut_match_set_name_directives = _coconut.unmatched  #83 (line in Coconut source)
                content = _coconut.unmatched  #83 (line in Coconut source)
                directives = _coconut.unmatched  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((content, directives))', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #83 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((content, directives))', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            _coconut_match_set_name_content = _coconut_match_temp_9[0]  #83 (line in Coconut source)
            _coconut_match_set_name_directives = _coconut_match_temp_9[1]  #83 (line in Coconut source)
            if _coconut_match_kwargs:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((content, directives))', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            content = _coconut_match_set_name_content  #83 (line in Coconut source)
            directives = _coconut_match_set_name_directives  #83 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #83 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((content, directives))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
            return _coconut_tail_call_of(TypeDefinition)(  #83 (line in Coconut source)
                x.typeName, content, _described(x.typeDescription, y.typeDescription), directives)  #84 (line in Coconut source)

    return _coconut_tail_call_of(each(ident, _coconut_where_parts_1).__fmap__)((((lambda _coconut_lambda_arg_0: ([(TypeDefinition(  #83 (line in Coconut source)
        x.typeName, content, _described(x.typeDescription, y.typeDescription), directives)) for  #84 (line in Coconut source)
        [content, directives] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stitch_operations)  #79 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _described(x: Maybe[str], y: Maybe[str]) -> Maybe[str]:  #92 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            elif _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #92 (line in Coconut source)
                _coconut.match_unhandled(x)  #92 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #92 (line in Coconut source)
                    pass  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_unhandled(x)  #92 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #92 (line in Coconut source)
                    pass  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #92 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #94 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #94 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #94 (line in Coconut source)
            return Just(_coconut_case_x_2 + _coconut_case_y_2)  #94 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #95 (line in Coconut source)
            _coconut_case_y_3 = _coconut_sentinel  #95 (line in Coconut source)
            return _coconut_case_y_3  #95 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_3):  #96 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #96 (line in Coconut source)
            return _coconut_case_x_3  #96 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Maybe[str]', "y": 'Maybe[str]', "return": 'Maybe[str]'})  #92 (line in Coconut source)
    def _described(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if _coconut_match_args_len == 2:  #94 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #94 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #94 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #94 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_13[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_1 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #94 (line in Coconut source)
                        _coconut_match_check_1 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)
                y = _coconut_match_set_name_y  #94 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x + y)  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #95 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_15  #95 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #95 (line in Coconut source)
                        _coconut_match_check_1 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, Nothing, 'Nothing', 0, ())  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                y = _coconut_match_set_name_y  #95 (line in Coconut source)

                return y  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #96 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #96 (line in Coconut source)
                        _coconut_match_check_1 = None  #96 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, Nothing, 'Nothing', 0, ())  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)

                return x  #96 (line in Coconut source)



        if not _coconut_match_check_1:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _described', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #92 (line in Coconut source)




@_coconut_tco  #99 (line in Coconut source)
def _merge_directives(x: Directives, y: Directives) -> GQLResult[Directives]:  #99 (line in Coconut source)
    return _coconut_tail_call_of(merged)(x, y, ((lambda _coconut_obj: _coconut_obj.directiveName) if TYPE_CHECKING else _coconut.operator.attrgetter("directiveName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_directives)  #99 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _stitch_content(x: TypeContent, y: TypeContent) -> GQLResult[TypeContent]:  #103 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, DataScalar, 'DataScalar', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(DataScalar, _coconut.typing.cast(DataScalar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
        if _coconut.isinstance(x, DataScalar) and _coconut.is_instance(y, _coconut_case_instance_4):  #105 (line in Coconut source)
            _coconut_case_y_4 = y  #105 (line in Coconut source)
            return Success(_coconut_case_y_4)  #105 (line in Coconut source)
        if _coconut.isinstance(x, DataObject) and _coconut.isinstance(y, DataObject):  #106 (line in Coconut source)
            i1 = _coconut.data_fields_tuple(_coconut.fields_of(DataObject)(x))[0]  #106 (line in Coconut source)
            fields1 = _coconut.data_fields_tuple(_coconut.fields_of(DataObject)(x))[1]  #106 (line in Coconut source)
            i2 = _coconut.data_fields_tuple(_coconut.fields_of(DataObject)(y))[0]  #106 (line in Coconut source)
            fields2 = _coconut.data_fields_tuple(_coconut.fields_of(DataObject)(y))[1]  #106 (line in Coconut source)
            return _joined(  #106 (line in Coconut source)
                fields1, fields2, _equal_or(((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #107 (line in Coconut source)
                ).__fmap__(lambda fields: DataObject([*i1, *i2], fields))  #108 (line in Coconut source)
        _coconut_case_x_4 = _coconut_case_y_5 = _coconut_sentinel  #109 (line in Coconut source)
        if _coconut_case_x_4 == _coconut_case_y_5:  #109 (line in Coconut source)
            return Success(_coconut_case_y_5)  #109 (line in Coconut source)
        return failed("Schema Stitching works only for objects")  #110 (line in Coconut source)


# Resolvers:


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'TypeContent', "y": 'TypeContent', "return": 'GQLResult[TypeContent]'})  #103 (line in Coconut source)
    def _stitch_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_2:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #105 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_19, DataScalar if TYPE_CHECKING or _coconut_type(DataScalar) is _coconut_type else _coconut_checkable(DataScalar))) and (_coconut.isinstance(_coconut_match_temp_20, DataScalar if TYPE_CHECKING or _coconut_type(DataScalar) is _coconut_type else _coconut_checkable(DataScalar))):  #105 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, DataScalar, 'DataScalar', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_20  #105 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_2 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #105 (line in Coconut source)
                        _coconut_match_check_2 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, DataScalar, 'DataScalar', 1, ())  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                y = _coconut_match_set_name_y  #105 (line in Coconut source)

                return _coconut_tail_call_of(Success)(y)  #105 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2:  #106 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #106 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_22, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject))) and (_coconut.isinstance(_coconut_match_temp_23, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject))):  #106 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #106 (line in Coconut source)
                        _coconut_match_set_name_i1 = _coconut_match_temp_24[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_fields1 = _coconut_match_temp_24[1]  #106 (line in Coconut source)
                        _coconut_match_set_name_i2 = _coconut_match_temp_25[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_fields2 = _coconut_match_temp_25[1]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_2 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #106 (line in Coconut source)
                        _coconut_match_check_2 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, DataObject, 'DataObject', 2, ())  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                i1 = _coconut_match_set_name_i1  #106 (line in Coconut source)
                fields1 = _coconut_match_set_name_fields1  #106 (line in Coconut source)
                i2 = _coconut_match_set_name_i2  #106 (line in Coconut source)
                fields2 = _coconut_match_set_name_fields2  #106 (line in Coconut source)

                return _coconut_tail_call_of(_joined(  #106 (line in Coconut source)
                    fields1, fields2, _equal_or(((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #107 (line in Coconut source)
                    ).__fmap__)(lambda fields: DataObject([*i1, *i2], fields))  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_27  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                y = _coconut_match_set_name_y  #109 (line in Coconut source)
                if x == y:  #109 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(y)  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_2 = False  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)

                return _coconut_tail_call_of(failed)("Schema Stitching works only for objects")  #110 (line in Coconut source)






        if not _coconut_match_check_2:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stitch_content', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #103 (line in Coconut source)




if TYPE_CHECKING:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def stitchResolvers(x: RootResolverValue, y: RootResolverValue) -> GQLResult[RootResolverValue]:  #116 (line in Coconut source)
        """
    stitch :: RootResolverValue e m -> RootResolverValue e m -> m (RootResolverValue e m)
    """  #116 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, OperationResolvers, 'OperationResolvers', 4)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, NamedResolversValue, 'NamedResolversValue', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        if _coconut.isinstance(x, OperationResolvers) and _coconut.isinstance(y, OperationResolvers):  #125 (line in Coconut source)
            q1 = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(  #122 (line in Coconut source)
                x))[0]  #125 (line in Coconut source)
            m1 = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(  #122 (line in Coconut source)
                x))[1]  #125 (line in Coconut source)
            s1 = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(  #122 (line in Coconut source)
                x))[2]  #125 (line in Coconut source)
            c1 = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(x))[3]  #125 (line in Coconut source)
            q2 = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(  #123 (line in Coconut source)
                y))[0]  #125 (line in Coconut source)
            m2 = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(  #123 (line in Coconut source)
                y))[1]  #125 (line in Coconut source)
            s2 = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(  #123 (line in Coconut source)
                y))[2]  #125 (line in Coconut source)
            c2 = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(y))[3]  #125 (line in Coconut source)
            return _optional(  #124 (line in Coconut source)
                lambda x, y: failed("can't merge  subscription applications"), c1, c2  #125 (line in Coconut source)
                ).__fmap__(_coconut_partial(OperationResolvers,  #126 (line in Coconut source)
                _merged_roots(q1, q2), _merged_roots(m1, m2), _merged_roots(s1, s2)))  #127 (line in Coconut source)
        if _coconut.isinstance(x, NamedResolversValue) and _coconut.isinstance(y, NamedResolversValue):  #129 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(NamedResolversValue)(x))[0]  #129 (line in Coconut source)
            _coconut_case_y_6 = _coconut.data_fields_tuple(_coconut.fields_of(NamedResolversValue)(y))[0]  #129 (line in Coconut source)
            return _joined(_coconut_case_x_5, _coconut_case_y_6, _stitch_named).__fmap__(NamedResolversValue)  #130 (line in Coconut source)
        return failed("only apps with same resolver model can be merged")  #131 (line in Coconut source)


else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'RootResolverValue', "y": 'RootResolverValue', "return": 'GQLResult[RootResolverValue]'})  #116 (line in Coconut source)
    def stitchResolvers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """
    stitch :: RootResolverValue e m -> RootResolverValue e m -> m (RootResolverValue e m)
    """  #116 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if not _coconut_match_check_3:  #121 (line in Coconut source)
            if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #121 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_28, OperationResolvers if TYPE_CHECKING or _coconut_type(OperationResolvers) is _coconut_type else _coconut_checkable(OperationResolvers))) and (_coconut.isinstance(_coconut_match_temp_29, OperationResolvers if TYPE_CHECKING or _coconut_type(OperationResolvers) is _coconut_type else _coconut_checkable(OperationResolvers))):  #121 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, OperationResolvers, 'OperationResolvers', 4)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, OperationResolvers, 'OperationResolvers', 4)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #121 (line in Coconut source)
                        _coconut_match_set_name_q1 = _coconut_match_temp_30[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_m1 = _coconut_match_temp_30[1]  #121 (line in Coconut source)
                        _coconut_match_set_name_s1 = _coconut_match_temp_30[2]  #121 (line in Coconut source)
                        _coconut_match_set_name_c1 = _coconut_match_temp_30[3]  #121 (line in Coconut source)
                        _coconut_match_set_name_q2 = _coconut_match_temp_31[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_m2 = _coconut_match_temp_31[1]  #121 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_temp_31[2]  #121 (line in Coconut source)
                        _coconut_match_set_name_c2 = _coconut_match_temp_31[3]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_3 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #121 (line in Coconut source)
                        _coconut_match_check_3 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_28, OperationResolvers, 'OperationResolvers', 4, ())  #121 (line in Coconut source)
            if _coconut_match_check_3:  #121 (line in Coconut source)
                q1 = _coconut_match_set_name_q1  #121 (line in Coconut source)
                m1 = _coconut_match_set_name_m1  #121 (line in Coconut source)
                s1 = _coconut_match_set_name_s1  #121 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #121 (line in Coconut source)
                q2 = _coconut_match_set_name_q2  #121 (line in Coconut source)
                m2 = _coconut_match_set_name_m2  #121 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #121 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #121 (line in Coconut source)

                return _coconut_tail_call_of(_optional(  #124 (line in Coconut source)
                    lambda x, y: failed("can't merge  subscription applications"), c1, c2  #125 (line in Coconut source)
                    ).__fmap__)(_coconut_partial(OperationResolvers,  #126 (line in Coconut source)
                    _merged_roots(q1, q2), _merged_roots(m1, m2), _merged_roots(s1, s2)))  #127 (line in Coconut source)

        if not _coconut_match_check_3:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2:  #129 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #129 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_32, NamedResolversValue if TYPE_CHECKING or _coconut_type(NamedResolversValue) is _coconut_type else _coconut_checkable(NamedResolversValue))) and (_coconut.isinstance(_coconut_match_temp_33, NamedResolversValue if TYPE_CHECKING or _coconut_type(NamedResolversValue) is _coconut_type else _coconut_checkable(NamedResolversValue))):  #129 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, NamedResolversValue, 'NamedResolversValue', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, NamedResolversValue, 'NamedResolversValue', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #129 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_35[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_3 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #129 (line in Coconut source)
                        _coconut_match_check_3 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, NamedResolversValue, 'NamedResolversValue', 1, ())  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)
                y = _coconut_match_set_name_y  #129 (line in Coconut source)

                return _coconut_tail_call_of(_joined(x, y, _stitch_named).__fmap__)(NamedResolversValue)  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #131 (line in Coconut source)
            if _coconut_match_args_len == 2:  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_3 = True  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)

                return _coconut_tail_call_of(failed)("only apps with same resolver model can be merged")  #131 (line in Coconut source)



        if not _coconut_match_check_3:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def stitchResolvers', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #116 (line in Coconut source)




@_coconut_tco  #134 (line in Coconut source)
def _merged_roots(x: T.Any, y: T.Any) -> ResolverState[ObjectTypeResolver]:  #134 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(given(mergeFields(xs, ys))) for [xs, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #136 (line in Coconut source)
    else:  #135 (line in Coconut source)
        @_coconut_tco  #135 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #135 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #135 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut.unmatched  #135 (line in Coconut source)
                xs = _coconut.unmatched  #136 (line in Coconut source)
                ys = _coconut.unmatched  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, ys))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_args[0]  #135 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2)):  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, ys))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_36[0]  #135 (line in Coconut source)
            _coconut_match_set_name_ys = _coconut_match_temp_36[1]  #135 (line in Coconut source)
            if _coconut_match_kwargs:  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, ys))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #135 (line in Coconut source)
            ys = _coconut_match_set_name_ys  #135 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #135 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, ys))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
            return _coconut_tail_call_of(given)(mergeFields(xs, ys))  #136 (line in Coconut source)

    return _coconut_tail_call_of(resolveAll([rootFields(x), rootFields(y)]).__bind__)(  #135 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(given(mergeFields(xs, ys))) for [xs, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged_roots)  #134 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def mergeFields(xs: ObjectTypeResolver, ys: ObjectTypeResolver) -> ObjectTypeResolver:  #140 (line in Coconut source)
    """
    merge :: ObjectTypeResolver m -> ObjectTypeResolver m -> f (ObjectTypeResolver m)
    -- those with the same name are both resolved, and joined
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #145 (line in Coconut source)
        name: (  #146 (line in Coconut source)
            _merged_values(xs[name], ys[name])  #147 (line in Coconut source)
            if name in xs and name in ys  #148 (line in Coconut source)
            else xs[name] if name in xs else ys[name])  #149 (line in Coconut source)
        for name in {**xs, **ys}})  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeFields)  #140 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _merged_values(x: T.Any, y: T.Any) -> Resolver:  #155 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_merge(a, b)) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #157 (line in Coconut source)
    else:  #156 (line in Coconut source)
        @_coconut_tco  #156 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #156 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #156 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #156 (line in Coconut source)
                a = _coconut.unmatched  #157 (line in Coconut source)
                b = _coconut.unmatched  #157 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_args[0]  #156 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 2)):  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_37[0]  #156 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_37[1]  #156 (line in Coconut source)
            if _coconut_match_kwargs:  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
            a = _coconut_match_set_name_a  #156 (line in Coconut source)
            b = _coconut_match_set_name_b  #156 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #156 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
            return _coconut_tail_call_of(_merge)(a, b)  #157 (line in Coconut source)

    return _coconut_tail_call_of(resolveAll([_forced(asResolverValue(x)), _forced(asResolverValue(y))]).__bind__)(  #156 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(_merge(a, b)) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged_values)  #155 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _forced(x: ResolverValue) -> Resolver:  #161 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, ResLazy, 'ResLazy', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        if _coconut.isinstance(x, ResLazy):  #163 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(ResLazy)(x))[0]  #163 (line in Coconut source)
            return asResolver(m).__bind__(_coconut_base_compose(asResolverValue, (_forced, 0, False)))  #163 (line in Coconut source)
        return given(x)  #164 (line in Coconut source)


else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'ResolverValue', "return": 'Resolver'})  #161 (line in Coconut source)
    def _forced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_4:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, ResLazy if TYPE_CHECKING or _coconut_type(ResLazy) is _coconut_type else _coconut_checkable(ResLazy)):  #163 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, ResLazy, 'ResLazy', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_39[0]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_4 = True  #163 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #163 (line in Coconut source)
                        _coconut_match_check_4 = None  #163 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_38, ResLazy, 'ResLazy', 1, ())  #163 (line in Coconut source)
            if _coconut_match_check_4:  #163 (line in Coconut source)
                m = _coconut_match_set_name_m  #163 (line in Coconut source)

                return _coconut_tail_call_of(asResolver(m).__bind__)(_coconut_base_compose(asResolverValue, (_forced, 0, False)))  #163 (line in Coconut source)

        if not _coconut_match_check_4:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_4 = True  #164 (line in Coconut source)
            if _coconut_match_check_4:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)

                return _coconut_tail_call_of(given)(x)  #164 (line in Coconut source)



        if not _coconut_match_check_4:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _forced', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #161 (line in Coconut source)




if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def _merge(x: ResolverValue, y: ResolverValue) -> Resolver:  #167 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, ResNull, 'ResNull', 0)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, ResScalar, 'ResScalar', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ResEnum, 'ResEnum', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, ResObject, 'ResObject', 2)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(ResNull, _coconut.typing.cast(ResNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #169 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(ResNull, _coconut.typing.cast(ResNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #169 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5) and _coconut.is_instance(y, _coconut_case_instance_6):  #169 (line in Coconut source)
            return given(ResNull())  #169 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(ResScalar, _coconut.typing.cast(ResScalar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #170 (line in Coconut source)
        if _coconut.isinstance(x, ResScalar) and _coconut.is_instance(y, _coconut_case_instance_7):  #170 (line in Coconut source)
            _coconut_case_y_7 = _coconut_sentinel  #170 (line in Coconut source)
            return given(_coconut_case_y_7)  #170 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(ResEnum, _coconut.typing.cast(ResEnum, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.isinstance(x, ResEnum) and _coconut.is_instance(y, _coconut_case_instance_8):  #171 (line in Coconut source)
            _coconut_case_y_8 = _coconut_sentinel  #171 (line in Coconut source)
            return given(_coconut_case_y_8)  #171 (line in Coconut source)
        if _coconut.isinstance(x, ResObject) and _coconut.isinstance(y, ResObject):  #172 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(ResObject)(x))[0]  #172 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(ResObject)(x))[1]  #172 (line in Coconut source)
            ys = _coconut.data_fields_tuple(_coconut.fields_of(ResObject)(y))[1]  #172 (line in Coconut source)
            return given(ResObject(name, mergeFields(xs, ys)))  #173 (line in Coconut source)
        return throwError(internal("can't merge: incompatible resolvers"))  #174 (line in Coconut source)


else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('1 x, y', {"x": 'ResolverValue', "y": 'ResolverValue', "return": 'Resolver'})  #167 (line in Coconut source)
    def _merge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
        if not _coconut_match_check_5:  #169 (line in Coconut source)
            if _coconut_match_args_len == 2:  #169 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #169 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_41, ResNull if TYPE_CHECKING or _coconut_type(ResNull) is _coconut_type else _coconut_checkable(ResNull))) and (_coconut.isinstance(_coconut_match_temp_42, ResNull if TYPE_CHECKING or _coconut_type(ResNull) is _coconut_type else _coconut_checkable(ResNull))):  #169 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, ResNull, 'ResNull', 0)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, ResNull, 'ResNull', 0)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_5 = True  #169 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #169 (line in Coconut source)
                        _coconut_match_check_5 = None  #169 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_41, ResNull, 'ResNull', 0, ())  #169 (line in Coconut source)
            if _coconut_match_check_5:  #169 (line in Coconut source)

                return _coconut_tail_call_of(given)(ResNull())  #169 (line in Coconut source)

        if not _coconut_match_check_5:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #170 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_45, ResScalar if TYPE_CHECKING or _coconut_type(ResScalar) is _coconut_type else _coconut_checkable(ResScalar))) and (_coconut.isinstance(_coconut_match_temp_46, ResScalar if TYPE_CHECKING or _coconut_type(ResScalar) is _coconut_type else _coconut_checkable(ResScalar))):  #170 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, ResScalar, 'ResScalar', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_46  #170 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_5 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #170 (line in Coconut source)
                        _coconut_match_check_5 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_45, ResScalar, 'ResScalar', 1, ())  #170 (line in Coconut source)
            if _coconut_match_check_5:  #170 (line in Coconut source)
                y = _coconut_match_set_name_y  #170 (line in Coconut source)

                return _coconut_tail_call_of(given)(y)  #170 (line in Coconut source)

        if not _coconut_match_check_5:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #171 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_48, ResEnum if TYPE_CHECKING or _coconut_type(ResEnum) is _coconut_type else _coconut_checkable(ResEnum))) and (_coconut.isinstance(_coconut_match_temp_49, ResEnum if TYPE_CHECKING or _coconut_type(ResEnum) is _coconut_type else _coconut_checkable(ResEnum))):  #171 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, ResEnum, 'ResEnum', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_49  #171 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_5 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #171 (line in Coconut source)
                        _coconut_match_check_5 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_48, ResEnum, 'ResEnum', 1, ())  #171 (line in Coconut source)
            if _coconut_match_check_5:  #171 (line in Coconut source)
                y = _coconut_match_set_name_y  #171 (line in Coconut source)

                return _coconut_tail_call_of(given)(y)  #171 (line in Coconut source)

        if not _coconut_match_check_5:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2:  #172 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #172 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_51, ResObject if TYPE_CHECKING or _coconut_type(ResObject) is _coconut_type else _coconut_checkable(ResObject))) and (_coconut.isinstance(_coconut_match_temp_52, ResObject if TYPE_CHECKING or _coconut_type(ResObject) is _coconut_type else _coconut_checkable(ResObject))):  #172 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, ResObject, 'ResObject', 2)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_52, ResObject, 'ResObject', 2)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_54 is not None):  #172 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_53[0]  #172 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_53[1]  #172 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_54[1]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_5 = True  #172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #172 (line in Coconut source)
                        _coconut_match_check_5 = None  #172 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_51, ResObject, 'ResObject', 2, ())  #172 (line in Coconut source)
            if _coconut_match_check_5:  #172 (line in Coconut source)
                name = _coconut_match_set_name_name  #172 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #172 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #172 (line in Coconut source)

                return _coconut_tail_call_of(given)(ResObject(name, mergeFields(xs, ys)))  #173 (line in Coconut source)

        if not _coconut_match_check_5:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_5 = True  #174 (line in Coconut source)
            if _coconut_match_check_5:  #174 (line in Coconut source)

                return _coconut_tail_call_of(throwError)(internal("can't merge: incompatible resolvers"))  #174 (line in Coconut source)



        if not _coconut_match_check_5:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #167 (line in Coconut source)




@_coconut_tco  #177 (line in Coconut source)
def _stitch_named(x: NamedResolver, y: NamedResolver) -> GQLResult[NamedResolver]:  #177 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            args = _coconut.typing.cast(_coconut.typing.Any, None)  #180 (line in Coconut source)
        else:  #178 (line in Coconut source)
            try: args = _coconut_lambda_locals_0['args'] if 'args' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #178 (line in Coconut source)
            except _coconut.NameError: pass  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(resolveAll(map(_stitch_results, xs, ys))) for [xs, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #181 (line in Coconut source)
        else:  #178 (line in Coconut source)
            @_coconut_tco  #178 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #178 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut.unmatched  #178 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut.unmatched  #178 (line in Coconut source)
                    xs = _coconut.unmatched  #181 (line in Coconut source)
                    ys = _coconut.unmatched  #181 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #178 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((xs, ys))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #178 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 2)):  #178 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((xs, ys))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_55[0]  #178 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_55[1]  #178 (line in Coconut source)
                if _coconut_match_kwargs:  #178 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((xs, ys))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #178 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #178 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #178 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, ys))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
                return _coconut_tail_call_of(resolveAll)(map(_stitch_results, xs, ys))  #181 (line in Coconut source)

        return _coconut_lambda_3  #178 (line in Coconut source)
    return _coconut_tail_call_of(Success)(NamedResolver(  #178 (line in Coconut source)
        x.resolverName,  #179 (line in Coconut source)
        lambda args: resolveAll([x.resolverFun(args), y.resolverFun(args)]).__bind__(  #180 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(resolveAll(map(_stitch_results, xs, ys))) for [xs, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #181 (line in Coconut source)
        (lambda: (lambda: args, ))))))))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stitch_named)  #177 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def _stitch_results(x: NamedResolverResult, y: NamedResolverResult) -> Resolver:  #186 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, NamedObjectResolver, 'NamedObjectResolver', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, NamedNullResolver, 'NamedNullResolver', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, NamedNullResolver, 'NamedNullResolver', 0)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        if _coconut.isinstance(x, NamedObjectResolver) and _coconut.isinstance(y, NamedObjectResolver):  #188 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(NamedObjectResolver)(x))[0]  #188 (line in Coconut source)
            ys = _coconut.data_fields_tuple(_coconut.fields_of(NamedObjectResolver)(y))[0]  #188 (line in Coconut source)
            return given(NamedObjectResolver(frozendict({**ys, **xs})))  #189 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(NamedNullResolver, _coconut.typing.cast(NamedNullResolver, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #190 (line in Coconut source)
            _coconut_case_y_9 = _coconut_sentinel  #190 (line in Coconut source)
            return given(_coconut_case_y_9)  #190 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(NamedNullResolver, _coconut.typing.cast(NamedNullResolver, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_10):  #191 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #191 (line in Coconut source)
            return given(_coconut_case_x_6)  #191 (line in Coconut source)
        _coconut_case_x_7 = _coconut_case_y_10 = _coconut_sentinel  #192 (line in Coconut source)
        if type(_coconut_case_x_7) is type(_coconut_case_y_10):  #192 (line in Coconut source)
            return given(_coconut_case_y_10)  #192 (line in Coconut source)
        return throwError("ResolverMap must have same Kind")  #193 (line in Coconut source)


else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'NamedResolverResult', "y": 'NamedResolverResult', "return": 'Resolver'})  #186 (line in Coconut source)
    def _stitch_results(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_6:  #188 (line in Coconut source)
            if _coconut_match_args_len == 2:  #188 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #188 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_56, NamedObjectResolver if TYPE_CHECKING or _coconut_type(NamedObjectResolver) is _coconut_type else _coconut_checkable(NamedObjectResolver))) and (_coconut.isinstance(_coconut_match_temp_57, NamedObjectResolver if TYPE_CHECKING or _coconut_type(NamedObjectResolver) is _coconut_type else _coconut_checkable(NamedObjectResolver))):  #188 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, NamedObjectResolver, 'NamedObjectResolver', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, NamedObjectResolver, 'NamedObjectResolver', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    if (_coconut_match_temp_58 is not None) and (_coconut_match_temp_59 is not None):  #188 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_58[0]  #188 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_59[0]  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_6 = True  #188 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #188 (line in Coconut source)
                        _coconut_match_check_6 = None  #188 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_56, NamedObjectResolver, 'NamedObjectResolver', 1, ())  #188 (line in Coconut source)
            if _coconut_match_check_6:  #188 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #188 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #188 (line in Coconut source)

                return _coconut_tail_call_of(given)(NamedObjectResolver(frozendict({**ys, **xs})))  #189 (line in Coconut source)

        if not _coconut_match_check_6:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, NamedNullResolver if TYPE_CHECKING or _coconut_type(NamedNullResolver) is _coconut_type else _coconut_checkable(NamedNullResolver)):  #190 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, NamedNullResolver, 'NamedNullResolver', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_61  #190 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_6 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #190 (line in Coconut source)
                        _coconut_match_check_6 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_60, NamedNullResolver, 'NamedNullResolver', 0, ())  #190 (line in Coconut source)
            if _coconut_match_check_6:  #190 (line in Coconut source)
                y = _coconut_match_set_name_y  #190 (line in Coconut source)

                return _coconut_tail_call_of(given)(y)  #190 (line in Coconut source)

        if not _coconut_match_check_6:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, NamedNullResolver if TYPE_CHECKING or _coconut_type(NamedNullResolver) is _coconut_type else _coconut_checkable(NamedNullResolver)):  #191 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, NamedNullResolver, 'NamedNullResolver', 0)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_6 = True  #191 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #191 (line in Coconut source)
                        _coconut_match_check_6 = None  #191 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_63, NamedNullResolver, 'NamedNullResolver', 0, ())  #191 (line in Coconut source)
            if _coconut_match_check_6:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return _coconut_tail_call_of(given)(x)  #191 (line in Coconut source)

        if not _coconut_match_check_6:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #192 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_65  #192 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_66  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_6 = True  #192 (line in Coconut source)
            if _coconut_match_check_6:  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)
                y = _coconut_match_set_name_y  #192 (line in Coconut source)
                if type(x) is type(y):  #192 (line in Coconut source)

                    return _coconut_tail_call_of(given)(y)  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_6 = False  #192 (line in Coconut source)

        if not _coconut_match_check_6:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 2:  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_6 = True  #193 (line in Coconut source)
            if _coconut_match_check_6:  #193 (line in Coconut source)

                return _coconut_tail_call_of(throwError)("ResolverMap must have same Kind")  #193 (line in Coconut source)



        if not _coconut_match_check_6:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stitch_results', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #186 (line in Coconut source)




__all__ = [  #196 (line in Coconut source)
    "mergeFields",  #197 (line in Coconut source)
    "stitchResolvers",  #198 (line in Coconut source)
    "stitchSchemas"]  #199 (line in Coconut source)
