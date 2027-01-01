#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf36acc9a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Hakyll/Web/Meta/JSONLD.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Meta.JSONLD (the hakyll package): what an article is, for search
engines.

    jsonldField("jsonld", postContext)

$jsonld("embed")$ is a script element, and $jsonld("raw")$ just what's in it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import fail  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import makeItem  #16 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilationNoResult  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerError  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerErrors  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerResult  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerThrow  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTry  #17 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import Context  #27 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import dateField  #27 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import functionField  #27 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import StringField  #27 (line in Coconut source)


@do  #35 (line in Coconut source)
@_coconut_lazy_annotated  #36 (line in Coconut source)
async def _found(context: Context[str], key: str) -> Compiler[str]:  #36 (line in Coconut source)
    dummy = await makeItem("dummy")  #37 (line in Coconut source)
    value = await asCompiler(context.unContext(key, [], dummy))  #38 (line in Coconut source)
    return (  #39 (line in Coconut source)
        pure(value.text) if (isinstance)(value, StringField)  #40 (line in Coconut source)
        else fail(f"Error: '{key}' is not a StringField"))  #41 (line in Coconut source)



if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _missing(key: str, errors: CompilerErrors[str]) -> Compiler[T.Any]:  #45 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, CompilationNoResult, 'CompilationNoResult', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationNoResult):  #47 (line in Coconut source)
            return compilerThrow(  #47 (line in Coconut source)
                [f"missing required field '{key}'",])  #48 (line in Coconut source)
        return compilerResult(CompilerError(errors))  #50 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 key, errors', {"key": 'str', "errors": 'CompilerErrors[str]', "return": 'Compiler[T.Any]'})  #45 (line in Coconut source)
    def _missing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CompilationNoResult if TYPE_CHECKING or _coconut_type(CompilationNoResult) is _coconut_type else _coconut_checkable(CompilationNoResult)):  #47 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, CompilationNoResult, 'CompilationNoResult', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #47 (line in Coconut source)
                        _coconut_match_check_0 = None  #47 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, CompilationNoResult, 'CompilationNoResult', 1, ())  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                key = _coconut_match_set_name_key  #47 (line in Coconut source)

                return _coconut_tail_call_of(compilerThrow)(  #47 (line in Coconut source)
                    [f"missing required field '{key}'",])  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("errors" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("errors")  #50 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_2  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #50 (line in Coconut source)

                return _coconut_tail_call_of(compilerResult)(CompilerError(errors))  #50 (line in Coconut source)



        if not _coconut_match_check_0:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _missing', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #45 (line in Coconut source)




@_coconut_tco  #53 (line in Coconut source)
def _required(context: Context[str], key: str) -> Compiler[str]:  #53 (line in Coconut source)
    return _coconut_tail_call_of(compilerTry(_found(context, key)).__bind__)(_coconut_partial(  #54 (line in Coconut source)
        either, _coconut_partial(_missing, key), Compiler.__pure__))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #53 (line in Coconut source)


@do  #59 (line in Coconut source)
@_coconut_lazy_annotated  #60 (line in Coconut source)
async def _json(context: Context[str]) -> Compiler[str]:  #60 (line in Coconut source)
    date = await _required(dateField("", "%Y-%m-%dT%H:%M:%S"), "")  #61 (line in Coconut source)
    title = await _required(context, "title")  #62 (line in Coconut source)
    return pure(encode({  #63 (line in Coconut source)
        "@context": "https://schema.org",  #64 (line in Coconut source)
        "@type": "Article",  #65 (line in Coconut source)
        "headline": title,  #66 (line in Coconut source)
        "datePublished": date  #67 (line in Coconut source)
        }).decode().replace("<", "\\u003c"))  #68 (line in Coconut source)



@_coconut_tco  #71 (line in Coconut source)
def jsonldField(key: str, context: Context[str]) -> Context[str]:  #71 (line in Coconut source)
    """
    jsonldField :: String -> Context String -> Context String
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(functionField)(key, lambda args, _: _field(key, context, args))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonldField)  #71 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def _field(key: str, context: Context[str], args: _coconut.typing.Sequence[str]) -> Compiler[str]:  #78 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #80 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #80 (line in Coconut source)
            return Compiler.__pure__(  #80 (line in Coconut source)
                f'<!-- Whoops! Try this instead: $if({key})$${key}("embed")$$endif$ -->')  #81 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #83 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #83 (line in Coconut source)
            _coconut_case_item_0 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            assert _coconut_case_item_0 == "raw"  #83 (line in Coconut source)
            return _json(context)  #83 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #84 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_item_1 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
            assert _coconut_case_item_1 == "embed"  #84 (line in Coconut source)
            return _json(context).__fmap__(  #84 (line in Coconut source)
                lambda json: f'<script type="application/ld+json">{json}</script>')  #85 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #87 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1:  #87 (line in Coconut source)
            return Compiler.__fail__(  #87 (line in Coconut source)
                f"invalid argument to jsonldField '{key}'. use \"raw\" or \"embed\"")  #88 (line in Coconut source)
        return Compiler.__fail__(f"too many arguments to jsonldField '{key}'")  #90 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('3 key, context, args', {"key": 'str', "context": 'Context[str]', "args": '_coconut.typing.Sequence[str]', "return": 'Compiler[str]'})  #78 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_1:  #80 (line in Coconut source)
            if not TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #80 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2]  #80 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 0):  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_1 = True  #80 (line in Coconut source)
                if _coconut_match_check_1:  #80 (line in Coconut source)
                    key = _coconut_match_set_name_key  #80 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #80 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(key, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

                    return _coconut_tail_call_of(Compiler.__pure__)(  #80 (line in Coconut source)
                        f'<!-- Whoops! Try this instead: $if({key})$${key}("embed")$$endif$ -->')  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #83 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[1]  #83 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #83 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 1) and (_coconut_match_temp_4[0] == "raw"):  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    context = _coconut_match_set_name_context  #83 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #83 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, context, ["raw"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

                    return _coconut_tail_call_of(_json)(context)  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #84 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[1]  #84 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2]  #84 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1) and (_coconut_match_temp_5[0] == "embed"):  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    context = _coconut_match_set_name_context  #84 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #84 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, context, ["embed"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)

                    return _coconut_tail_call_of(_json(context).__fmap__)(  #84 (line in Coconut source)
                        lambda json: f'<script type="application/ld+json">{json}</script>')  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #87 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #87 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1):  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
                if _coconut_match_check_1:  #87 (line in Coconut source)
                    key = _coconut_match_set_name_key  #87 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #87 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(key, _, [_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)

                    return _coconut_tail_call_of(Compiler.__fail__)(  #87 (line in Coconut source)
                        f"invalid argument to jsonldField '{key}'. use \"raw\" or \"embed\"")  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                key = _coconut_match_set_name_key  #90 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__fail__)(f"too many arguments to jsonldField '{key}'")  #90 (line in Coconut source)



        if _coconut_match_check_1 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




__all__ = [  #93 (line in Coconut source)
    "jsonldField",]  #94 (line in Coconut source)
