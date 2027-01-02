#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8789bd0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Base.Pretty (the HaTeX package): LaTeX laid out to be read, with
what's in an environment indented. render gives something that's closer to
what was written, and much faster.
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



from prelude.base.classes import mconcat  #7 (line in Coconut source)
from prelude.Data.List import lines  #8 (line in Coconut source)
from prelude.Data.Maybe import maybe  #9 (line in Coconut source)
from prelude.Prettyprinter import AvailablePerLine  #10 (line in Coconut source)
from prelude.Prettyprinter import Doc  #10 (line in Coconut source)
from prelude.Prettyprinter import LayoutOptions  #10 (line in Coconut source)
from prelude.Prettyprinter import align  #10 (line in Coconut source)
from prelude.Prettyprinter import braces  #10 (line in Coconut source)
from prelude.Prettyprinter import brackets  #10 (line in Coconut source)
from prelude.Prettyprinter import encloseSep  #10 (line in Coconut source)
from prelude.Prettyprinter import hardline  #10 (line in Coconut source)
from prelude.Prettyprinter import indent  #10 (line in Coconut source)
from prelude.Prettyprinter import layoutSmart  #10 (line in Coconut source)
from prelude.Prettyprinter import line  #10 (line in Coconut source)
from prelude.Prettyprinter import list as list  #10 (line in Coconut source)
from prelude.Prettyprinter import pretty  #10 (line in Coconut source)
from prelude.Prettyprinter import softline  #10 (line in Coconut source)
from prelude.Prettyprinter import vsep  #10 (line in Coconut source)
from prelude.Prettyprinter.Render.String import renderString  #27 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX.Base.Internal")  # NOQA (all of LaTeX's syntax)  #28 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import *  # NOQA (all of LaTeX's syntax)  #28 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of LaTeX's syntax)  #28 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import render  #29 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def docLaTeX(l: LaTeX) -> Doc:  #32 (line in Coconut source)
        """
    docLaTeX :: LaTeX -> Doc ()
    """  #32 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #32 (line in Coconut source)
            if _coconut.isinstance(l, _coconut.unhandled_data_type(TeXRaw, 1)[0] or TeXRaw) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXComm, 2)[0] or TeXComm) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXCommS, 1)[0] or TeXCommS) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXEnv, 3)[0] or TeXEnv) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXMath, 2)[0] or TeXMath) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXLineBreak, 2)[0] or TeXLineBreak) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXBraces, 1)[0] or TeXBraces) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXComment, 1)[0] or TeXComment) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXSeq, 2)[0] or TeXSeq) or _coconut.isinstance(l, _coconut.unhandled_data_type(TeXEmpty, 0)[0] or TeXEmpty):  #32 (line in Coconut source)
                pass  #32 (line in Coconut source)
            else:  #32 (line in Coconut source)
                _coconut.match_must_be_total(l)  #32 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, TeXRaw, 'TeXRaw', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TeXCommS, 'TeXCommS', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TeXMath, 'TeXMath', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TeXLineBreak, 'TeXLineBreak', 2)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TeXBraces, 'TeXBraces', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, TeXComment, 'TeXComment', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, TeXComment, 'TeXComment', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, TeXEmpty, 'TeXEmpty', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        if _coconut.isinstance(l, TeXRaw):  #37 (line in Coconut source)
            _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXRaw)(l))[0]  #37 (line in Coconut source)
            return pretty(_coconut_case_text_0)  #37 (line in Coconut source)
        if _coconut.isinstance(l, TeXComm):  #38 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXComm)(l))[0]  #38 (line in Coconut source)
            _coconut_case_args_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXComm)(l))[1]  #38 (line in Coconut source)
            return mconcat([  #38 (line in Coconut source)
                pretty("\\" + _coconut_case_name_0), align(mconcat(map(_doc_arg, _coconut_case_args_0))), softline])  #39 (line in Coconut source)
        if _coconut.isinstance(l, TeXCommS):  #41 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(TeXCommS)(l))[0]  #41 (line in Coconut source)
            return mconcat([pretty("\\" + _coconut_case_name_1), softline])  #41 (line in Coconut source)
        if _coconut.isinstance(l, TeXEnv):  #42 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(TeXEnv)(l))[0]  #42 (line in Coconut source)
            _coconut_case_args_1 = _coconut.data_fields_tuple(_coconut.fields_of(TeXEnv)(l))[1]  #42 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXEnv)(l))[2]  #42 (line in Coconut source)
            return mconcat([  #42 (line in Coconut source)
                line,  #43 (line in Coconut source)
                docLaTeX(TeXComm("begin", (FixArg(TeXRaw(protectString(_coconut_case_name_2))), *_coconut_case_args_1))),  #44 (line in Coconut source)
                indent(4, docLaTeX(_coconut_case_body_0)),  #45 (line in Coconut source)
                line,  #46 (line in Coconut source)
                docLaTeX(TeXComm("end", (FixArg(TeXRaw(protectString(_coconut_case_name_2))),)))])  #47 (line in Coconut source)
        if _coconut.isinstance(l, TeXMath):  #49 (line in Coconut source)
            kind = _coconut.data_fields_tuple(_coconut.fields_of(TeXMath)(l))[0]  #49 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(TeXMath)(l))[1]  #49 (line in Coconut source)
            _coconut_where_start_0, _coconut_where_end_0 = delimiters(kind)  #52 (line in Coconut source)
            return mconcat([  #49 (line in Coconut source)
                pretty(_coconut_where_start_0), docLaTeX(_coconut_case_body_1), pretty(_coconut_where_end_0)])  #50 (line in Coconut source)

        if _coconut.isinstance(l, TeXLineBreak):  #53 (line in Coconut source)
            space = _coconut.data_fields_tuple(_coconut.fields_of(TeXLineBreak)(l))[0]  #53 (line in Coconut source)
            starred = _coconut.data_fields_tuple(_coconut.fields_of(TeXLineBreak)(l))[1]  #53 (line in Coconut source)
            return mconcat([  #53 (line in Coconut source)
                pretty("\\\\"),  #54 (line in Coconut source)
                maybe(pretty(""), _coconut_base_compose(render, (pretty, 0, False), (brackets, 0, False)), space),  #55 (line in Coconut source)
                pretty("*" if starred else "")])  #56 (line in Coconut source)
        if _coconut.isinstance(l, TeXBraces):  #58 (line in Coconut source)
            _coconut_case_body_2 = _coconut.data_fields_tuple(_coconut.fields_of(TeXBraces)(l))[0]  #58 (line in Coconut source)
            return braces(docLaTeX(_coconut_case_body_2))  #58 (line in Coconut source)
        if _coconut.isinstance(l, TeXComment) and _coconut.bool():  #59 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TeXComment)(l))[0]  #59 (line in Coconut source)
            assert _coconut_case_item_0 == ""  #59 (line in Coconut source)
            return mconcat([pretty("%"), hardline])  #59 (line in Coconut source)
        if _coconut.isinstance(l, TeXComment):  #61 (line in Coconut source)
            _coconut_case_text_1 = _coconut.data_fields_tuple(_coconut.fields_of(TeXComment)(  #60 (line in Coconut source)
                l))[0]  #61 (line in Coconut source)
            return mconcat([  #60 (line in Coconut source)
                align(vsep([pretty("% " + l) for l in lines(_coconut_case_text_1)])), hardline])  #61 (line in Coconut source)
        if _coconut.isinstance(l, TeXSeq):  #63 (line in Coconut source)
            _coconut_case_l_0 = l  #63 (line in Coconut source)
            return mconcat(map(docLaTeX, spine(_coconut_case_l_0)))  #63 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(TeXEmpty, _coconut.typing.cast(TeXEmpty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #64 (line in Coconut source)
        if _coconut.is_instance(l, _coconut_case_instance_0):  #64 (line in Coconut source)
            return pretty("")  #64 (line in Coconut source)


        raise _coconut.NotImplementedError  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 l', {"l": 'LaTeX', "return": 'Doc'})  #32 (line in Coconut source)
    def docLaTeX(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    docLaTeX :: LaTeX -> Doc ()
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, TeXRaw if TYPE_CHECKING or _coconut_type(TeXRaw) is _coconut_type else _coconut_checkable(TeXRaw)):  #37 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, TeXRaw, 'TeXRaw', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_2[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #37 (line in Coconut source)
                        _coconut_match_check_0 = None  #37 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, TeXRaw, 'TeXRaw', 1, ())  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                text = _coconut_match_set_name_text  #37 (line in Coconut source)

                return _coconut_tail_call_of(pretty)(text)  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, TeXComm if TYPE_CHECKING or _coconut_type(TeXComm) is _coconut_type else _coconut_checkable(TeXComm)):  #38 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_4[0]  #38 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_4[1]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #38 (line in Coconut source)
                        _coconut_match_check_0 = None  #38 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, TeXComm, 'TeXComm', 2, ())  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                name = _coconut_match_set_name_name  #38 (line in Coconut source)
                args = _coconut_match_set_name_args  #38 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)([  #38 (line in Coconut source)
                    pretty("\\" + name), align(mconcat(map(_doc_arg, args))), softline])  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, TeXCommS if TYPE_CHECKING or _coconut_type(TeXCommS) is _coconut_type else _coconut_checkable(TeXCommS)):  #41 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, TeXCommS, 'TeXCommS', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #41 (line in Coconut source)
                        _coconut_match_check_0 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, TeXCommS, 'TeXCommS', 1, ())  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                name = _coconut_match_set_name_name  #41 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)([pretty("\\" + name), softline])  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, TeXEnv if TYPE_CHECKING or _coconut_type(TeXEnv) is _coconut_type else _coconut_checkable(TeXEnv)):  #42 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, TeXEnv, 'TeXEnv', 3)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #42 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #42 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_8[1]  #42 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_8[2]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, TeXEnv, 'TeXEnv', 3, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                name = _coconut_match_set_name_name  #42 (line in Coconut source)
                args = _coconut_match_set_name_args  #42 (line in Coconut source)
                body = _coconut_match_set_name_body  #42 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)([  #42 (line in Coconut source)
                    line,  #43 (line in Coconut source)
                    docLaTeX(TeXComm("begin", (FixArg(TeXRaw(protectString(name))), *args))),  #44 (line in Coconut source)
                    indent(4, docLaTeX(body)),  #45 (line in Coconut source)
                    line,  #46 (line in Coconut source)
                    docLaTeX(TeXComm("end", (FixArg(TeXRaw(protectString(name))),)))])  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, TeXMath if TYPE_CHECKING or _coconut_type(TeXMath) is _coconut_type else _coconut_checkable(TeXMath)):  #49 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, TeXMath, 'TeXMath', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_10[0]  #49 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_10[1]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #49 (line in Coconut source)
                        _coconut_match_check_0 = None  #49 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, TeXMath, 'TeXMath', 2, ())  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #49 (line in Coconut source)
                body = _coconut_match_set_name_body  #49 (line in Coconut source)

                _coconut_where_start_0, _coconut_where_end_0 = delimiters(kind)  #52 (line in Coconut source)
                return _coconut_tail_call_of(mconcat)(  #49 (line in Coconut source)
                    [pretty(_coconut_where_start_0), docLaTeX(body), pretty(_coconut_where_end_0)])  #50 (line in Coconut source)


        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TeXLineBreak if TYPE_CHECKING or _coconut_type(TeXLineBreak) is _coconut_type else _coconut_checkable(TeXLineBreak)):  #53 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, TeXLineBreak, 'TeXLineBreak', 2)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_space = _coconut_match_temp_12[0]  #53 (line in Coconut source)
                        _coconut_match_set_name_starred = _coconut_match_temp_12[1]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #53 (line in Coconut source)
                        _coconut_match_check_0 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, TeXLineBreak, 'TeXLineBreak', 2, ())  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                space = _coconut_match_set_name_space  #53 (line in Coconut source)
                starred = _coconut_match_set_name_starred  #53 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)([  #53 (line in Coconut source)
                    pretty("\\\\"),  #54 (line in Coconut source)
                    maybe(pretty(""), _coconut_base_compose(render, (pretty, 0, False), (brackets, 0, False)), space),  #55 (line in Coconut source)
                    pretty("*" if starred else "")])  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, TeXBraces if TYPE_CHECKING or _coconut_type(TeXBraces) is _coconut_type else _coconut_checkable(TeXBraces)):  #58 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, TeXBraces, 'TeXBraces', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_14[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, TeXBraces, 'TeXBraces', 1, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                body = _coconut_match_set_name_body  #58 (line in Coconut source)

                return _coconut_tail_call_of(braces)(docLaTeX(body))  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if not TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TeXComment if TYPE_CHECKING or _coconut_type(TeXComment) is _coconut_type else _coconut_checkable(TeXComment))) if _coconut_match_args_len == 1 else False  #59 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #59 (line in Coconut source)
                if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, TeXComment if TYPE_CHECKING or _coconut_type(TeXComment) is _coconut_type else _coconut_checkable(TeXComment))):  #59 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_15, TeXComment, 'TeXComment', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == ""):  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #59 (line in Coconut source)
                            _coconut_match_check_0 = None  #59 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, TeXComment, 'TeXComment', 1, ())  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)

                    return _coconut_tail_call_of(mconcat)([pretty("%"), hardline])  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #60 (line in Coconut source)
                if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #60 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, TeXComment if TYPE_CHECKING or _coconut_type(TeXComment) is _coconut_type else _coconut_checkable(TeXComment))):  #60 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, TeXComment, 'TeXComment', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #60 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_17[0]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_0 = True  #60 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #60 (line in Coconut source)
                            _coconut_match_check_0 = None  #60 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, TeXComment, 'TeXComment', 1, ())  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    text = _coconut_match_set_name_text  #60 (line in Coconut source)

                    return _coconut_tail_call_of(mconcat)([  #60 (line in Coconut source)
                        align(vsep([pretty("% " + l) for l in lines(text)])), hardline])  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, TeXSeq if TYPE_CHECKING or _coconut_type(TeXSeq) is _coconut_type else _coconut_checkable(TeXSeq)):  #63 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_18  #63 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, TeXSeq, 'TeXSeq', 2)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #63 (line in Coconut source)
                        _coconut_match_check_0 = None  #63 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, TeXSeq, 'TeXSeq', 2, ())  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                l = _coconut_match_set_name_l  #63 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)(map(docLaTeX, spine(l)))  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, TeXEmpty if TYPE_CHECKING or _coconut_type(TeXEmpty) is _coconut_type else _coconut_checkable(TeXEmpty)):  #64 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, TeXEmpty, 'TeXEmpty', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #64 (line in Coconut source)
                        _coconut_match_check_0 = None  #64 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, TeXEmpty, 'TeXEmpty', 0, ())  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)

                return _coconut_tail_call_of(pretty)("")  #64 (line in Coconut source)



        if not _coconut_match_check_0:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def docLaTeX', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #32 (line in Coconut source)




if TYPE_CHECKING:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def _doc_arg(arg: TeXArg) -> Doc:  #67 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #67 (line in Coconut source)
            if _coconut.isinstance(arg, _coconut.unhandled_data_type(FixArg, 1)[0] or FixArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(OptArg, 1)[0] or OptArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(MOptArg, 1)[0] or MOptArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(SymArg, 1)[0] or SymArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(MSymArg, 1)[0] or MSymArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(ParArg, 1)[0] or ParArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(MParArg, 1)[0] or MParArg):  #67 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #67 (line in Coconut source)
                _coconut.match_must_be_total(arg)  #67 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, FixArg, 'FixArg', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, OptArg, 'OptArg', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, MOptArg, 'MOptArg', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SymArg, 'SymArg', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, MSymArg, 'MSymArg', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, ParArg, 'ParArg', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, MParArg, 'MParArg', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut.isinstance(arg, FixArg):  #69 (line in Coconut source)
            _coconut_case_l_1 = _coconut.data_fields_tuple(_coconut.fields_of(FixArg)(arg))[0]  #69 (line in Coconut source)
            return braces(docLaTeX(_coconut_case_l_1))  #69 (line in Coconut source)
        if _coconut.isinstance(arg, OptArg):  #70 (line in Coconut source)
            _coconut_case_l_2 = _coconut.data_fields_tuple(_coconut.fields_of(OptArg)(arg))[0]  #70 (line in Coconut source)
            return brackets(docLaTeX(_coconut_case_l_2))  #70 (line in Coconut source)
        if _coconut.isinstance(arg, MOptArg):  #71 (line in Coconut source)
            _coconut_case_ls_0 = _coconut.data_fields_tuple(_coconut.fields_of(MOptArg)(arg))[0]  #71 (line in Coconut source)
            return list([*map(docLaTeX, _coconut_case_ls_0),]) if _coconut_case_ls_0 else pretty("")  #71 (line in Coconut source)
        if _coconut.isinstance(arg, SymArg):  #72 (line in Coconut source)
            _coconut_case_l_3 = _coconut.data_fields_tuple(_coconut.fields_of(SymArg)(arg))[0]  #72 (line in Coconut source)
            return _between("<>", [_coconut_case_l_3,])  #72 (line in Coconut source)
        if _coconut.isinstance(arg, MSymArg):  #73 (line in Coconut source)
            _coconut_case_ls_1 = _coconut.data_fields_tuple(_coconut.fields_of(MSymArg)(arg))[0]  #73 (line in Coconut source)
            return _between("<>", _coconut_case_ls_1)  #73 (line in Coconut source)
        if _coconut.isinstance(arg, ParArg):  #74 (line in Coconut source)
            _coconut_case_l_4 = _coconut.data_fields_tuple(_coconut.fields_of(ParArg)(arg))[0]  #74 (line in Coconut source)
            return _between("()", [_coconut_case_l_4,])  #74 (line in Coconut source)
        if _coconut.isinstance(arg, MParArg):  #75 (line in Coconut source)
            _coconut_case_ls_2 = _coconut.data_fields_tuple(_coconut.fields_of(MParArg)(arg))[0]  #75 (line in Coconut source)
            return _between("()", _coconut_case_ls_2)  #75 (line in Coconut source)


        raise _coconut.NotImplementedError  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('1 arg', {"arg": 'TeXArg', "return": 'Doc'})  #67 (line in Coconut source)
    def _doc_arg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_1:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, FixArg if TYPE_CHECKING or _coconut_type(FixArg) is _coconut_type else _coconut_checkable(FixArg)):  #69 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, FixArg, 'FixArg', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_23[0]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_1 = True  #69 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #69 (line in Coconut source)
                        _coconut_match_check_1 = None  #69 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, FixArg, 'FixArg', 1, ())  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                l = _coconut_match_set_name_l  #69 (line in Coconut source)

                return _coconut_tail_call_of(braces)(docLaTeX(l))  #69 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, OptArg if TYPE_CHECKING or _coconut_type(OptArg) is _coconut_type else _coconut_checkable(OptArg)):  #70 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, OptArg, 'OptArg', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_25[0]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_1 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #70 (line in Coconut source)
                        _coconut_match_check_1 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, OptArg, 'OptArg', 1, ())  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                l = _coconut_match_set_name_l  #70 (line in Coconut source)

                return _coconut_tail_call_of(brackets)(docLaTeX(l))  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, MOptArg if TYPE_CHECKING or _coconut_type(MOptArg) is _coconut_type else _coconut_checkable(MOptArg)):  #71 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, MOptArg, 'MOptArg', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_27[0]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_1 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #71 (line in Coconut source)
                        _coconut_match_check_1 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, MOptArg, 'MOptArg', 1, ())  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #71 (line in Coconut source)

                if ls:  #71 (line in Coconut source)
                    return _coconut_tail_call_of(list)([*map(docLaTeX, ls),])  #71 (line in Coconut source)
                return _coconut_tail_call_of(pretty)("")  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, SymArg if TYPE_CHECKING or _coconut_type(SymArg) is _coconut_type else _coconut_checkable(SymArg)):  #72 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, SymArg, 'SymArg', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_29[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #72 (line in Coconut source)
                        _coconut_match_check_1 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, SymArg, 'SymArg', 1, ())  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                l = _coconut_match_set_name_l  #72 (line in Coconut source)

                return _coconut_tail_call_of(_between)("<>", [l,])  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, MSymArg if TYPE_CHECKING or _coconut_type(MSymArg) is _coconut_type else _coconut_checkable(MSymArg)):  #73 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, MSymArg, 'MSymArg', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_31[0]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #73 (line in Coconut source)
                        _coconut_match_check_1 = None  #73 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, MSymArg, 'MSymArg', 1, ())  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #73 (line in Coconut source)

                return _coconut_tail_call_of(_between)("<>", ls)  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, ParArg if TYPE_CHECKING or _coconut_type(ParArg) is _coconut_type else _coconut_checkable(ParArg)):  #74 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, ParArg, 'ParArg', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_33[0]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #74 (line in Coconut source)
                        _coconut_match_check_1 = None  #74 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, ParArg, 'ParArg', 1, ())  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                l = _coconut_match_set_name_l  #74 (line in Coconut source)

                return _coconut_tail_call_of(_between)("()", [l,])  #74 (line in Coconut source)

        if not _coconut_match_check_1:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, MParArg if TYPE_CHECKING or _coconut_type(MParArg) is _coconut_type else _coconut_checkable(MParArg)):  #75 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, MParArg, 'MParArg', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_35[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #75 (line in Coconut source)
                        _coconut_match_check_1 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, MParArg, 'MParArg', 1, ())  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #75 (line in Coconut source)

                return _coconut_tail_call_of(_between)("()", ls)  #75 (line in Coconut source)



        if not _coconut_match_check_1:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _doc_arg', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #67 (line in Coconut source)




@_coconut_tco  #78 (line in Coconut source)
def _between(ends: str, ls: _coconut.typing.Sequence[LaTeX]) -> Doc:  #78 (line in Coconut source)
    return _coconut_tail_call_of(encloseSep)(  #78 (line in Coconut source)
        pretty(ends[0]), pretty(ends[1]), pretty(","), [*map(docLaTeX, ls),])  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def prettyLaTeX(l: LaTeX) -> str:  #83 (line in Coconut source)
    """
    prettyLaTeX :: LaTeX -> String
    -- in lines of 60 characters, if possible
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(renderString)(layoutSmart(LayoutOptions(AvailablePerLine(60, 1)), docLaTeX(l)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyLaTeX)  #83 (line in Coconut source)


__all__ = [  #91 (line in Coconut source)
    "docLaTeX",  #92 (line in Coconut source)
    "prettyLaTeX"]  #93 (line in Coconut source)
