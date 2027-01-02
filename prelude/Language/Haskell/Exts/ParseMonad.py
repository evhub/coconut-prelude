#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5281ccb9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Haskell/Exts/ParseMonad.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Exts.ParseMonad: what parsing gives, how to parse, and the
monad that the parser and its lexer are in, whose actions are functions of an
immutable state.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.Language.Haskell.Exts.Comments import Comment  #12 (line in Coconut source)
from prelude.Language.Haskell.Exts.Extension import Extension  #13 (line in Coconut source)
from prelude.Language.Haskell.Exts.Extension import Haskell2010  #13 (line in Coconut source)
from prelude.Language.Haskell.Exts.Extension import KnownExtension  #13 (line in Coconut source)
from prelude.Language.Haskell.Exts.Extension import Language  #13 (line in Coconut source)
from prelude.Language.Haskell.Exts.Extension import impliesExts  #13 (line in Coconut source)
from prelude.Language.Haskell.Exts.Extension import toExtensionList  #13 (line in Coconut source)
from prelude.Language.Haskell.Exts.ExtScheme import ExtScheme  #16 (line in Coconut source)
from prelude.Language.Haskell.Exts.ExtScheme import isEnabled  #16 (line in Coconut source)
from prelude.Language.Haskell.Exts.Fixity import Fixity  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.Fixity import preludeFixities  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import SrcLoc  #18 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import noLoc  #18 (line in Coconut source)


# Results:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ParseResult: 'ParseResult[_coconut.typing.Any]'  #25 (line in Coconut source)
@deriving(Ord)  #24 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ParseResult'))  #25 (line in Coconut source)
class _coconut_union_ParseResult(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data ParseResult a = ParseOk a | ParseFailed SrcLoc String
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ParseResult[_coconut.typing.Any]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParseResult[_coconut.typing.Any]]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('ParseOk', 'ParseFailed')  #25 (line in Coconut source)

    @staticmethod  #32 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ParseResult[_coconut_typevar_B_0]:  #33 (line in Coconut source)
        return ParseOk(x)  #33 (line in Coconut source)


    if TYPE_CHECKING:  #35 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[ParseOk[_coconut_typevar_A_0], ParseFailed[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ParseResult[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #35 (line in Coconut source)
                if _coconut.isinstance(self, ParseOk) or _coconut.isinstance(self, ParseFailed):  #35 (line in Coconut source)
                    pass  #35 (line in Coconut source)
                else:  #35 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #35 (line in Coconut source)
            if _coconut.isinstance(self, ParseOk):  #37 (line in Coconut source)
                x = self.x  #37 (line in Coconut source)
                return ParseOk(func(x))  #37 (line in Coconut source)
            if _coconut.isinstance(self, ParseFailed):  #38 (line in Coconut source)
                loc = self.loc  #38 (line in Coconut source)
                message = self.message  #38 (line in Coconut source)
                return ParseFailed(loc, message)  #38 (line in Coconut source)

            raise _coconut.NotImplementedError  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #35 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #35 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #35 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ParseOk):  #37 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, ParseOk, 'ParseOk', 1)  #37 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #37 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #37 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)
                    func = _coconut_match_set_name_func  #37 (line in Coconut source)

                    return ParseOk(func(x))  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2:  #38 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, ParseFailed):  #38 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, ParseFailed, 'ParseFailed', 2)  #38 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_loc = _coconut_match_temp_4[0]  #38 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_4[1]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    loc = _coconut_match_set_name_loc  #38 (line in Coconut source)
                    message = _coconut_match_set_name_message  #38 (line in Coconut source)

                    return ParseFailed(loc, message)  #38 (line in Coconut source)


            if _coconut_match_check_0 is False:  #35 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




    if TYPE_CHECKING:  #40 (line in Coconut source)
        @_coconut_tco  #40 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[ParseOk[_coconut_typevar_A_0], ParseFailed[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], ParseResult[_coconut_typevar_B_2]]) -> ParseResult[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #40 (line in Coconut source)
                if _coconut.isinstance(self, ParseOk) or _coconut.isinstance(self, ParseFailed):  #40 (line in Coconut source)
                    pass  #40 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #40 (line in Coconut source)
            if _coconut.isinstance(self, ParseOk):  #42 (line in Coconut source)
                x = self.x  #42 (line in Coconut source)
                return func(x)  #42 (line in Coconut source)
            if _coconut.isinstance(self, ParseFailed):  #43 (line in Coconut source)
                loc = self.loc  #43 (line in Coconut source)
                message = self.message  #43 (line in Coconut source)
                return ParseFailed(loc, message)  #43 (line in Coconut source)

            raise _coconut.NotImplementedError  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        @_coconut_tco  #40 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #40 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #40 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #40 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #40 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
            if not _coconut_match_check_1:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #42 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, ParseOk):  #42 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, ParseOk, 'ParseOk', 1)  #42 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #42 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_1 = True  #42 (line in Coconut source)
                if _coconut_match_check_1:  #42 (line in Coconut source)
                    x = _coconut_match_set_name_x  #42 (line in Coconut source)
                    func = _coconut_match_set_name_func  #42 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #42 (line in Coconut source)

            if not _coconut_match_check_1:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 2:  #43 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ParseFailed):  #43 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, ParseFailed, 'ParseFailed', 2)  #43 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_loc = _coconut_match_temp_9[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_9[1]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_1 = True  #43 (line in Coconut source)
                if _coconut_match_check_1:  #43 (line in Coconut source)
                    loc = _coconut_match_set_name_loc  #43 (line in Coconut source)
                    message = _coconut_match_set_name_message  #43 (line in Coconut source)

                    return ParseFailed(loc, message)  #43 (line in Coconut source)


            if _coconut_match_check_1 is False:  #40 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




    @staticmethod  #45 (line in Coconut source)
    def __fail__(message: str) -> ParseResult[T.Any]:  #46 (line in Coconut source)
        return ParseFailed(noLoc, message)  #46 (line in Coconut source)


    if TYPE_CHECKING:  #48 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[ParseOk[_coconut_typevar_A_0], ParseFailed[_coconut_typevar_A_0]], other: ParseResult[_coconut_typevar_B_3]) -> ParseResult[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #48 (line in Coconut source)
                if _coconut.isinstance(self, ParseOk) or _coconut.isinstance(self, ParseFailed):  #48 (line in Coconut source)
                    pass  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #48 (line in Coconut source)
            if _coconut.isinstance(self, ParseOk) and _coconut.isinstance(other, ParseOk):  #50 (line in Coconut source)
                x = self.x  #50 (line in Coconut source)
                y = other.x  #50 (line in Coconut source)
                return ParseOk((mappend)(T.cast(T.Any, x), y))  #50 (line in Coconut source)
            if _coconut.isinstance(self, ParseOk):  #51 (line in Coconut source)
                err = _coconut_sentinel  #51 (line in Coconut source)
                return err  #51 (line in Coconut source)
            if _coconut.isinstance(self, ParseFailed):  #52 (line in Coconut source)
                loc = self.loc  #52 (line in Coconut source)
                message = self.message  #52 (line in Coconut source)
                return ParseFailed(loc, message)  #52 (line in Coconut source)


            raise _coconut.NotImplementedError  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #48 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #48 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #48 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
            if not _coconut_match_check_2:  #50 (line in Coconut source)
                if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #50 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_10, ParseOk)) and (_coconut.isinstance(_coconut_match_temp_11, ParseOk)):  #50 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, ParseOk, 'ParseOk', 1)  #50 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_11, ParseOk, 'ParseOk', 1)  #50 (line in Coconut source)
                        if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #50 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #50 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_13[0]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_2 = True  #50 (line in Coconut source)
                if _coconut_match_check_2:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    y = _coconut_match_set_name_y  #50 (line in Coconut source)

                    return ParseOk((mappend)(T.cast(T.Any, x), y))  #50 (line in Coconut source)

            if not _coconut_match_check_2:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ParseOk):  #51 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, ParseOk, 'ParseOk', 1)  #51 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_15  #51 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_2 = True  #51 (line in Coconut source)
                if _coconut_match_check_2:  #51 (line in Coconut source)
                    err = _coconut_match_set_name_err  #51 (line in Coconut source)

                    return err  #51 (line in Coconut source)

            if not _coconut_match_check_2:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2:  #52 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, ParseFailed):  #52 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, ParseFailed, 'ParseFailed', 2)  #52 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_loc = _coconut_match_temp_18[0]  #52 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_18[1]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_2 = True  #52 (line in Coconut source)
                if _coconut_match_check_2:  #52 (line in Coconut source)
                    loc = _coconut_match_set_name_loc  #52 (line in Coconut source)
                    message = _coconut_match_set_name_message  #52 (line in Coconut source)

                    return ParseFailed(loc, message)  #52 (line in Coconut source)



            if _coconut_match_check_2 is False:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__[B]', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_ParseOk(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('x',)  #29 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_ParseOk(_coconut.NamedTuple("ParseOk", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class ParseOk(_coconut_union_ParseResult[_coconut_typevar_A_0], _coconut_data_fields_ParseOk[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('x',)  #29 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        x: _coconut_typevar_A_0  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #29 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #29 (line in Coconut source)
        __iter_getitem__ = None  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_ParseFailed(_coconut.typing.Tuple['SrcLoc', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('loc', 'message')  #30 (line in Coconut source)
        def __new__(cls, loc: 'SrcLoc', message: 'str') -> 'ParseFailed[_coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def loc(self) -> 'SrcLoc':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def message(self) -> 'str':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_ParseFailed(_coconut.NamedTuple("ParseFailed", [("loc", 'SrcLoc'), ("message", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class ParseFailed(_coconut_union_ParseResult[_coconut_typevar_A_0], _coconut_data_fields_ParseFailed[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('loc', 'message')  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        loc: SrcLoc  #30 (line in Coconut source)
        message: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (loc, message,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('loc', 'message'))  #30 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    ParseResult: _coconut.typing.TypeAlias = _coconut.typing.Union[ParseOk[_coconut_typevar_A_0], ParseFailed[_coconut_typevar_A_0]]  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_ParseResult.__union_variants__ = (ParseOk, ParseFailed)  #25 (line in Coconut source)
    _coconut_union_ParseResult.__union__ = _coconut_union_ParseResult  #25 (line in Coconut source)
    ParseResult = _coconut_union_ParseResult  #25 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def fromParseResult(r: ParseResult[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #55 (line in Coconut source)
        """
    fromParseResult :: ParseResult a -> a
    -- or an error that says where and why it failed
    """  #55 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #55 (line in Coconut source)
            if _coconut.isinstance(r, ParseOk):  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            elif _coconut.isinstance(r, ParseFailed):  #55 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = r[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SrcLoc, 3)[0] or SrcLoc):  #55 (line in Coconut source)
                    pass  #55 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(r)  #55 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, SrcLoc, 'SrcLoc', 3)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        if _coconut.isinstance(r, ParseOk):  #61 (line in Coconut source)
            x = r.x  #61 (line in Coconut source)
            return x  #61 (line in Coconut source)
        if _coconut.isinstance(r, ParseFailed) and _coconut.isinstance(r.loc, SrcLoc) and _coconut.bool():  #62 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(SrcLoc)(r.loc))[0]  #62 (line in Coconut source)
            line = _coconut.data_fields_tuple(_coconut.fields_of(SrcLoc)(r.loc))[1]  #62 (line in Coconut source)
            column = _coconut.data_fields_tuple(_coconut.fields_of(SrcLoc)(r.loc))[2]  #62 (line in Coconut source)
            message = r.message  #62 (line in Coconut source)
            return error(  #62 (line in Coconut source)
                f"fromParseResult: Parse failed at [{name}] ({line}:{column}): {message}")  #63 (line in Coconut source)


        # Ways to parse:


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('1 r')  #55 (line in Coconut source)
    def fromParseResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    fromParseResult :: ParseResult a -> a
    -- or an error that says where and why it failed
    """  #55 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_3:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, ParseOk):  #61 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, ParseOk, 'ParseOk', 1)  #61 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_3 = True  #61 (line in Coconut source)
            if _coconut_match_check_3:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return x  #61 (line in Coconut source)

        if not _coconut_match_check_3:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, ParseFailed):  #62 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, ParseFailed, 'ParseFailed', 2)  #62 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #62 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22[0]  #62 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_22[1]  #62 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_23, SrcLoc if TYPE_CHECKING or _coconut_type(SrcLoc) is _coconut_type else _coconut_checkable(SrcLoc)):  #62 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, SrcLoc, 'SrcLoc', 3)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                            if _coconut_match_temp_24 is not None:  #62 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_24[0]  #62 (line in Coconut source)
                                _coconut_match_set_name_line = _coconut_match_temp_24[1]  #62 (line in Coconut source)
                                _coconut_match_set_name_column = _coconut_match_temp_24[2]  #62 (line in Coconut source)
                                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                    _coconut_match_check_3 = True  #62 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #62 (line in Coconut source)
                                _coconut_match_check_3 = None  #62 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_23, SrcLoc, 'SrcLoc', 3, ())  #62 (line in Coconut source)
            if _coconut_match_check_3:  #62 (line in Coconut source)
                name = _coconut_match_set_name_name  #62 (line in Coconut source)
                line = _coconut_match_set_name_line  #62 (line in Coconut source)
                column = _coconut_match_set_name_column  #62 (line in Coconut source)
                message = _coconut_match_set_name_message  #62 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #62 (line in Coconut source)
                    f"fromParseResult: Parse failed at [{name}] ({line}:{column}): {message}")  #63 (line in Coconut source)






        if not _coconut_match_check_3:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromParseResult[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #55 (line in Coconut source)




class ParseMode(_coconut.NamedTuple("ParseMode", [("parseFilename", 'str'), ("baseLanguage", 'Language'), ("extensions", '_coconut.typing.Sequence[Extension]'), ("ignoreLanguagePragmas", 'bool'), ("ignoreLinePragmas", 'bool'), ("fixities", 'Maybe[_coconut.typing.Sequence[Fixity]]'), ("ignoreFunctionArity", 'bool')])):  #70 (line in Coconut source)
    """
    data ParseMode = ParseMode
        { parseFilename :: String           -- for the locations
        , baseLanguage :: Language
        , extensions :: [Extension]         -- on top of the language's
        , ignoreLanguagePragmas :: Bool     -- only parseFile goes by them
        , ignoreLinePragmas :: Bool
        , fixities :: Maybe [Fixity]        -- Nothing leaves all operators
                                            --  associating to the left
        , ignoreFunctionArity :: Bool       -- allow a function's equations to
                                            --  have different numbers of
                                            --  arguments
        }
    """  #92 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('parseFilename', 'baseLanguage', 'extensions', 'ignoreLanguagePragmas', 'ignoreLinePragmas', 'fixities', 'ignoreFunctionArity')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        parseFilename: str  #70 (line in Coconut source)
        baseLanguage: Language  #70 (line in Coconut source)
        extensions: _coconut.typing.Sequence[Extension]  #70 (line in Coconut source)
        ignoreLanguagePragmas: bool  #70 (line in Coconut source)
        ignoreLinePragmas: bool  #70 (line in Coconut source)
        fixities: Maybe[_coconut.typing.Sequence[Fixity]]  #70 (line in Coconut source)
        ignoreFunctionArity: bool  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parseFilename, baseLanguage, extensions, ignoreLanguagePragmas, ignoreLinePragmas, fixities, ignoreFunctionArity,) = _coconut.data_field_getters(7)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    def __new__(cls,  #70 (line in Coconut source)
        parseFilename: str="<unknown>.hs",  #71 (line in Coconut source)
        baseLanguage: Language=Haskell2010(),  #72 (line in Coconut source)
        extensions: _coconut.typing.Sequence[Extension]=(),  #73 (line in Coconut source)
        ignoreLanguagePragmas: bool=False,  #74 (line in Coconut source)
        ignoreLinePragmas: bool=True,  #75 (line in Coconut source)
        fixities: Maybe[_coconut.typing.Sequence[Fixity]]=Just(preludeFixities),  #76 (line in Coconut source)
        ignoreFunctionArity: bool=False):  #77 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (parseFilename, baseLanguage, extensions, ignoreLanguagePragmas, ignoreLinePragmas, fixities, ignoreFunctionArity))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #70 (line in Coconut source)
        _field_defaults = {"parseFilename": __new__.__defaults__[0], "baseLanguage": __new__.__defaults__[1], "extensions": __new__.__defaults__[2], "ignoreLanguagePragmas": __new__.__defaults__[3], "ignoreLinePragmas": __new__.__defaults__[4], "fixities": __new__.__defaults__[5], "ignoreFunctionArity": __new__.__defaults__[6]}  #70 (line in Coconut source)
    __record_syntax__ = True  #94 (line in Coconut source)


    # The state:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parseFilename', 'baseLanguage', 'extensions', 'ignoreLanguagePragmas', 'ignoreLinePragmas', 'fixities', 'ignoreFunctionArity'))  #94 (line in Coconut source)

class Failed(Exception):  #100 (line in Coconut source)
    """What a step of the parser or the lexer raises."""  #101 (line in Coconut source)

    def __init__(self, loc: SrcLoc, message: str):  #103 (line in Coconut source)
        super().__init__(loc, message)  #104 (line in Coconut source)
        self.loc = loc  # NOQA (this is how exceptions keep their fields)  #105 (line in Coconut source)
        self.message = message  # NOQA (this is how exceptions keep their fields)  #106 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (this is how exceptions keep their fields)  #106 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (this is how exceptions keep their fields)  #106 (line in Coconut source)

class _coconut_union_ExtContext(_coconut.union_base):  #109 (line in Coconut source)
    """
    data ExtContext
    -- what part of XML or a regular pattern the lexer is in
    """  #113 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    if TYPE_CHECKING:  #109 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CodeCtxt], _coconut.typing.Type[HarpCtxt], _coconut.typing.Type[TagCtxt], _coconut.typing.Type[ChildCtxt], _coconut.typing.Type[CloseTagCtxt], _coconut.typing.Type[CodeTagCtxt]], ...]]'  #109 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExtContext]]'  #109 (line in Coconut source)
    else:  #109 (line in Coconut source)
        _coconut_union_variants = ('CodeCtxt', 'HarpCtxt', 'TagCtxt', 'ChildCtxt', 'CloseTagCtxt', 'CodeTagCtxt')  #109 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExtContext = _coconut.class_named(_coconut_py_str('ExtContext'))(_coconut_union_ExtContext)  #109 (line in Coconut source)
class CodeCtxt(_coconut_union_ExtContext, _coconut.collections.namedtuple("CodeCtxt", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

class HarpCtxt(_coconut_union_ExtContext, _coconut.collections.namedtuple("HarpCtxt", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

class TagCtxt(_coconut_union_ExtContext, _coconut.collections.namedtuple("TagCtxt", ()), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ()  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

class ChildCtxt(_coconut_union_ExtContext, _coconut.collections.namedtuple("ChildCtxt", ()), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ()  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

class CloseTagCtxt(_coconut_union_ExtContext, _coconut.collections.namedtuple("CloseTagCtxt", ()), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ()  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)

class CodeTagCtxt(_coconut_union_ExtContext, _coconut.collections.namedtuple("CodeTagCtxt", ()), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ()  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)



if TYPE_CHECKING:  #109 (line in Coconut source)
    ExtContext: _coconut.typing.TypeAlias = CodeCtxt | HarpCtxt | TagCtxt | ChildCtxt | CloseTagCtxt | CodeTagCtxt  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    _coconut_union_ExtContext.__union_variants__ = (CodeCtxt, HarpCtxt, TagCtxt, ChildCtxt, CloseTagCtxt, CodeTagCtxt)  #109 (line in Coconut source)
    _coconut_union_ExtContext.__union__ = _coconut_union_ExtContext  #109 (line in Coconut source)
    ExtContext = _coconut_union_ExtContext  #109 (line in Coconut source)

class ParseState(_coconut.NamedTuple("ParseState", [("text", 'str'), ("at", 'int'), ("column", 'int'), ("line", 'int'), ("loc", 'SrcLoc'), ("layouts", 'T.Tuple[int, ...]'), ("saved", 'T.Tuple[frozenset[KnownExtension], ...]'), ("tags", 'T.Tuple[ExtContext, ...]'), ("afterDo", 'bool'), ("closing", 'bool'), ("comments", 'T.Any'), ("filename", 'str'), ("moduleFile", 'str'), ("extensions", 'frozenset[KnownExtension]'), ("ignoreLinePragmas", 'bool'), ("ignoreFunctionArity", 'bool')])):  #122 (line in Coconut source)
    """
    type ParseState
    -- where the lexer is, where the last token started, the columns of the
    --  blocks around it (0 for those in braces), and whether the next token
    --  closes a block that turned out to be empty. Column 0 stands for a
    --  token's place being a new line again, after a block was closed there
    """  #146 (line in Coconut source)

    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('text', 'at', 'column', 'line', 'loc', 'layouts', 'saved', 'tags', 'afterDo', 'closing', 'comments', 'filename', 'moduleFile', 'extensions', 'ignoreLinePragmas', 'ignoreFunctionArity')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        text: str  #122 (line in Coconut source)
        at: int  #122 (line in Coconut source)
        column: int  #122 (line in Coconut source)
        line: int  #122 (line in Coconut source)
        loc: SrcLoc  #122 (line in Coconut source)
        layouts: T.Tuple[int, ...]  #122 (line in Coconut source)
        saved: T.Tuple[frozenset[KnownExtension], ...]  #122 (line in Coconut source)
        tags: T.Tuple[ExtContext, ...]  #122 (line in Coconut source)
        afterDo: bool  #122 (line in Coconut source)
        closing: bool  #122 (line in Coconut source)
        comments: T.Any  #122 (line in Coconut source)
        filename: str  #122 (line in Coconut source)
        moduleFile: str  #122 (line in Coconut source)
        extensions: frozenset[KnownExtension]  #122 (line in Coconut source)
        ignoreLinePragmas: bool  #122 (line in Coconut source)
        ignoreFunctionArity: bool  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, at, column, line, loc, layouts, saved, tags, afterDo, closing, comments, filename, moduleFile, extensions, ignoreLinePragmas, ignoreFunctionArity,) = _coconut.data_field_getters(16)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)

    @_coconut_tco  #148 (line in Coconut source)
    def enabled(self, scheme: _coconut.typing.Union[KnownExtension, ExtScheme, None]) -> bool:  #148 (line in Coconut source)
        return _coconut_tail_call_of((isEnabled))(scheme, self.extensions)  #149 (line in Coconut source)


    def indent(self) -> int:  #151 (line in Coconut source)
        return self.layouts[0] if self.layouts else 0  #151 (line in Coconut source)


    @_coconut_tco  #153 (line in Coconut source)
    def popped(self) -> ParseState:  #153 (line in Coconut source)
        """
        popContext
        """  #156 (line in Coconut source)
        if self.layouts:  #157 (line in Coconut source)
            return _coconut_tail_call_of(self._replace)(layouts=self.layouts[1:])  #157 (line in Coconut source)
        return _coconut_tail_call_of(failing)(  #157 (line in Coconut source)
            self, "Unexpected }")  #158 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def begun(self) -> ParseState:  #161 (line in Coconut source)
        """
        pushCurrentContext
        -- starts a block at the last token, whose column says whether it's
        --  within the block around it
        """  #166 (line in Coconut source)
        column = self.loc.srcColumn  #167 (line in Coconut source)
        outside = column < self.indent() if self.afterDo else column <= self.indent()  #168 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #169 (line in Coconut source)
            layouts=(column, *self.layouts),  #170 (line in Coconut source)
            afterDo=False,  #171 (line in Coconut source)
            closing=self.closing or outside)  #172 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def adding(self, extension: KnownExtension) -> ParseState:  #175 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(extensions=self.extensions | {*impliesExts([extension,])})  #176 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'at', 'column', 'line', 'loc', 'layouts', 'saved', 'tags', 'afterDo', 'closing', 'comments', 'filename', 'moduleFile', 'extensions', 'ignoreLinePragmas', 'ignoreFunctionArity'))  #176 (line in Coconut source)

def failing(s: ParseState, message: str, loc: _coconut.typing.Optional[SrcLoc]=None) -> T.Any:  #179 (line in Coconut source)
    """Fails where the last token is, or somewhere else."""  #180 (line in Coconut source)
    raise Failed((s.loc if loc is None else loc), message)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing)  #179 (line in Coconut source)


def initialState(mode: ParseMode, text: str) -> ParseState:  #184 (line in Coconut source)
    return ParseState(  #185 (line in Coconut source)
        text,  #186 (line in Coconut source)
        0,  #187 (line in Coconut source)
        0,  #188 (line in Coconut source)
        1,  #189 (line in Coconut source)
        SrcLoc(mode.parseFilename, 1, 1), (), (), (),  #190 (line in Coconut source)
        False,  #194 (line in Coconut source)
        False,  #195 (line in Coconut source)
        None,  #196 (line in Coconut source)
        mode.parseFilename,  #197 (line in Coconut source)
        mode.parseFilename,  #198 (line in Coconut source)
        frozenset(toExtensionList(mode.baseLanguage, mode.extensions)),  #199 (line in Coconut source)
        mode.ignoreLinePragmas,  #200 (line in Coconut source)
        mode.ignoreFunctionArity)  #201 (line in Coconut source)


# The monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialState)  #184 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #214 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #219 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #221 (line in Coconut source)
if TYPE_CHECKING:  #208 (line in Coconut source)
    class _coconut_data_fields_P(_coconut.typing.Tuple['_coconut.typing.Callable[[ParseState], (_coconut.typing.Tuple[_coconut_typevar_A_2, ParseState])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #208 (line in Coconut source)
        __match_args__ = ('runP',)  #208 (line in Coconut source)
        def __new__(cls, runP: '_coconut.typing.Callable[[ParseState], (_coconut.typing.Tuple[_coconut_typevar_A_2, ParseState])]'):  #208 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #208 (line in Coconut source)
        @_coconut.property  #208 (line in Coconut source)
        def runP(self) -> '_coconut.typing.Callable[[ParseState], (_coconut.typing.Tuple[_coconut_typevar_A_2, ParseState])]':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    class _coconut_data_fields_P(_coconut.NamedTuple("P", [("runP", '_coconut.typing.Callable[[ParseState], (_coconut.typing.Tuple[_coconut_typevar_A_2, ParseState])]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #208 (line in Coconut source)
        __slots__ = ()  #208 (line in Coconut source)
class P(_coconut_data_fields_P[_coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #208 (line in Coconut source)
    """
    newtype P a
    -- an action of the parser, which raises Failed if it fails
    """  #212 (line in Coconut source)

    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('runP',)  #208 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        runP: _coconut.typing.Callable[[ParseState], (_coconut.typing.Tuple[_coconut_typevar_A_2, ParseState])]  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runP,) = _coconut.data_field_getters(1)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #208 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #208 (line in Coconut source)
        __iter_getitem__ = None  #208 (line in Coconut source)

    @_coconut_tco  #214 (line in Coconut source)
    def __fmap__(self,  #214 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_4]) -> P[_coconut_typevar_B_4]:  #215 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #214 (line in Coconut source)
            lambda x: P(lambda s: (func(x), s)))  #215 (line in Coconut source)


    @staticmethod  #218 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_5) -> P[_coconut_typevar_B_5]:  #219 (line in Coconut source)
        return P(_coconut_partial((_coconut_comma_op), x))  #219 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], P[_coconut_typevar_B_6]]) -> P[_coconut_typevar_B_6]:  #221 (line in Coconut source)
        return P(_coconut_partial(_bound, self, func))  #221 (line in Coconut source)


    @staticmethod  #223 (line in Coconut source)
    def __fail__(message: str) -> P[T.Any]:  #224 (line in Coconut source)
        return P(lambda s: failing(s, message))  #224 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runP',))  #224 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #227 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def _bound(action: P[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], P[_coconut_typevar_B_7]], s: ParseState) -> (_coconut.typing.Tuple[_coconut_typevar_B_7, ParseState]):  #227 (line in Coconut source)
    x, s2 = action.runP(s)  #228 (line in Coconut source)
    return _coconut_tail_call_of(func(x).runP)(s2)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #227 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #232 (line in Coconut source)

def asking(func: _coconut.typing.Callable[[ParseState], _coconut_typevar_A_4]) -> P[_coconut_typevar_A_4]:  #232 (line in Coconut source)
    """An action that looks at the state."""  #233 (line in Coconut source)
    return P(lambda s: (func(s), s))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asking)  #232 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def runParserWithModeComments(  #237 (line in Coconut source)
    mode: ParseMode,  #238 (line in Coconut source)
    action: P[_coconut_typevar_A_5],  #239 (line in Coconut source)
    text: str  #240 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Sequence[Comment]])]:  #241 (line in Coconut source)
    """
    runParserWithModeComments :: ParseMode -> P a -> String -> ParseResult (a, [Comment])
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_ran)(action, initialState(mode, text))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParserWithModeComments)  #237 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #248 (line in Coconut source)

def _ran(action: P[_coconut_typevar_A_6], s: ParseState) -> ParseResult[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut.typing.Sequence[Comment]])]:  #248 (line in Coconut source)
    try:  #249 (line in Coconut source)
        x, end = action.runP(s)  #250 (line in Coconut source)
    except Failed as err:  #251 (line in Coconut source)
        return ParseFailed(err.loc, err.message)  #252 (line in Coconut source)
    return ParseOk((x, _unlinked(end.comments)))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ran)  #248 (line in Coconut source)


def _unlinked(comments: T.Any) -> T.List[Comment]:  #256 (line in Coconut source)
    return (  #257 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #258 (line in Coconut source)
        [*takewhile((lambda c: c is not None), iterate(lambda c: c and c[1], comments)),]])[::-1]  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #256 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def runParserWithMode(mode: ParseMode, action: P[_coconut_typevar_A_7], text: str) -> ParseResult[_coconut_typevar_A_7]:  #263 (line in Coconut source)
    """
    runParserWithMode :: ParseMode -> P a -> String -> ParseResult a
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(runParserWithModeComments(mode, action, text).__fmap__)(_coconut.operator.itemgetter((0)))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParserWithMode)  #263 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def runParser(action: P[_coconut_typevar_A_8], text: str) -> ParseResult[_coconut_typevar_A_8]:  #270 (line in Coconut source)
    """
    runParser :: P a -> String -> ParseResult a
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(runParserWithMode)(ParseMode(), action, text)  #274 (line in Coconut source)


#: getSrcLoc :: P SrcLoc
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #270 (line in Coconut source)


getSrcLoc: P[SrcLoc] = asking(((lambda _coconut_obj: _coconut_obj.loc) if TYPE_CHECKING else _coconut.operator.attrgetter("loc")))  #278 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)


__all__ = [  #281 (line in Coconut source)
    "asking",  #282 (line in Coconut source)
    "ChildCtxt",  #283 (line in Coconut source)
    "CloseTagCtxt",  #284 (line in Coconut source)
    "CodeCtxt",  #285 (line in Coconut source)
    "CodeTagCtxt",  #286 (line in Coconut source)
    "failing",  #287 (line in Coconut source)
    "ExtContext",  #288 (line in Coconut source)
    "Failed",  #289 (line in Coconut source)
    "fromParseResult",  #290 (line in Coconut source)
    "getSrcLoc",  #291 (line in Coconut source)
    "HarpCtxt",  #292 (line in Coconut source)
    "initialState",  #293 (line in Coconut source)
    "P",  #294 (line in Coconut source)
    "ParseFailed",  #295 (line in Coconut source)
    "ParseMode",  #296 (line in Coconut source)
    "ParseOk",  #297 (line in Coconut source)
    "ParseResult",  #298 (line in Coconut source)
    "ParseState",  #299 (line in Coconut source)
    "runParser",  #300 (line in Coconut source)
    "runParserWithMode",  #301 (line in Coconut source)
    "runParserWithModeComments",  #302 (line in Coconut source)
    "TagCtxt"]  #303 (line in Coconut source)
