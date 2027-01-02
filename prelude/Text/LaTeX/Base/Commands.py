#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4c53125

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Commands.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Base.Commands (the HaTeX package): LaTeX's own commands and
environments.

    document(
        maketitle,
        section("Hello"),
        "This is ", emph("very"), " simple.",
    )

What's inside of a command can be any number of things, which go one after
the other; a command that has nothing inside, such as maketitle, is a value.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.Maybe import maybe  #18 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Command  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inside  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import comm0  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import command  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import command2  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import commS  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import environment  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import raw  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Ex  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Measure  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MOptArg  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import OptArg  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXArg  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXBraces  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComment  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEnv  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXLineBreak  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftL  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftListL  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import toLaTeXC  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import render  #49 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import renderAppend  #49 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #49 (line in Coconut source)
from prelude.Text.LaTeX.Base.Syntax import between  #50 (line in Coconut source)
from prelude.Text.LaTeX.Base.Texy import texy  #51 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import ClassName  #52 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import HPos  #52 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import PackageName  #52 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import PageStyle  #52 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import Pos  #52 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import TableSpec  #52 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import CenterColumn  #52 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import VerticalLine  #52 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import LaTeXT  #62 (line in Coconut source)


def _option(x: T.Any) -> _coconut.typing.Sequence[TeXArg]:  #65 (line in Coconut source)
    return (OptArg(rendertex(x)),)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _optional(mx: Maybe[T.Any]) -> _coconut.typing.Sequence[TeXArg]:  #68 (line in Coconut source)
    """The optional argument for something that there might be."""  #69 (line in Coconut source)
    return _coconut_tail_call_of(maybe)((), _option, mx)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #68 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _fixed(x: T.Any) -> TeXArg:  #73 (line in Coconut source)
    return _coconut_tail_call_of(FixArg)(rendertex(x))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #73 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _command_with(name: str, args: _coconut.typing.Sequence[TeXArg], ls: _coconut.typing.Sequence[Inside]) -> T.Any:  #76 (line in Coconut source)
    """A command with some arguments, and then one that's whatever is inside."""  #77 (line in Coconut source)
    return _coconut_tail_call_of(liftL)(lambda l: TeXComm(name, (*args, FixArg(l))), *ls)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command_with)  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _environment_with(name: str, args: _coconut.typing.Sequence[TeXArg], ls: _coconut.typing.Sequence[Inside]) -> T.Any:  #81 (line in Coconut source)
    return _coconut_tail_call_of(liftL)(_coconut_partial(  #81 (line in Coconut source)
        TeXEnv, name, tuple(args)), *ls)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment_with)  #81 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _command_maybe(name: str, mx: Maybe[Inline]) -> LaTeX:  #86 (line in Coconut source)
    """A command that might have an optional argument."""  #87 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)(name, maybe((), lambda x: (OptArg(toLaTeXC(x)),), mx))  #88 (line in Coconut source)


# The document:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command_maybe)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def comment(text: str) -> LaTeX:  #94 (line in Coconut source)
    """
    comment :: LaTeXC l => Text -> l
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(TeXComment)(text)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(comment)  #94 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut.typing.overload  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def commented(l: Inline, text: str) -> LaTeX:  #101 (line in Coconut source)
        """
    (%:) :: LaTeXC l => l -> Text -> l
    -- something, and then a comment: "Some text." `commented` "Why it's here."
    """  #101 (line in Coconut source)

        return liftListL(joined, (l, comment(text)))  #108 (line in Coconut source)


    #: maketitle, ... :: LaTeXC l => l
    @_coconut.typing.overload  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def commented(l: Inside, text: str) -> LaTeXT[T.Any, Unit]:  #101 (line in Coconut source)
        """
    (%:) :: LaTeXC l => l -> Text -> l
    -- something, and then a comment: "Some text." `commented` "Why it's here."
    """  #101 (line in Coconut source)

        return liftListL(joined, (l, comment(text)))  #108 (line in Coconut source)



    @_coconut_tco  #101 (line in Coconut source)
    def commented(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    (%:) :: LaTeXC l => l -> Text -> l
    -- something, and then a comment: "Some text." `commented` "Why it's here."
    """  #101 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 l, text')  #101 (line in Coconut source)
    def commented(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    (%:) :: LaTeXC l => l -> Text -> l
    -- something, and then a comment: "Some text." `commented` "Why it's here."
    """  #101 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #108 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #108 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_0  #108 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_1  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                l = _coconut_match_set_name_l  #108 (line in Coconut source)
                text = _coconut_match_set_name_text  #108 (line in Coconut source)

                return _coconut_tail_call_of(liftListL)(joined, (l, comment(text)))  #108 (line in Coconut source)




        if _coconut_match_check_0 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def commented', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




maketitle = comm0("maketitle")  #112 (line in Coconut source)
tableofcontents = comm0("tableofcontents")  #113 (line in Coconut source)
appendix = comm0("appendix")  #114 (line in Coconut source)

#: title, date, ... :: LaTeXC l => l -> l
title = command("title")  #117 (line in Coconut source)
date = command("date")  #118 (line in Coconut source)
author = command("author")  #119 (line in Coconut source)
thanks = command("thanks")  #120 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut.typing.overload  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def institute(short: Maybe[Inline], *ls: Inline) -> LaTeX:  #123 (line in Coconut source)
        """
    institute :: LaTeXC l => Maybe l -> l -> l
    """  #123 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #123 (line in Coconut source)
    @_coconut.typing.overload  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def institute(short: Maybe[Inline], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #123 (line in Coconut source)
        """
    institute :: LaTeXC l => Maybe l -> l -> l
    """  #123 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def institute(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """
    institute :: LaTeXC l => Maybe l -> l -> l
    """  #123 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('0 short, *ls')  #123 (line in Coconut source)
    def institute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """
    institute :: LaTeXC l => Maybe l -> l -> l
    """  #123 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("short" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #129 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("short")  #129 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_temp_2  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                short = _coconut_match_set_name_short  #129 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #129 (line in Coconut source)

                return _coconut_tail_call_of(_command_with)(  #129 (line in Coconut source)
                    "institute", maybe((), lambda x: (OptArg(toLaTeXC(x)),), short), ls)  #130 (line in Coconut source)



        if _coconut_match_check_1 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def institute', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




@_coconut_tco  #134 (line in Coconut source)
def usepackage(options: _coconut.typing.Iterable[Inline], name: PackageName) -> LaTeX:  #134 (line in Coconut source)
    """
    usepackage :: LaTeXC l => [l] -> PackageName -> l
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)(  #138 (line in Coconut source)
        "usepackage", (MOptArg(tuple(map(toLaTeXC, options))), FixArg(TeXRaw(name))))  #139 (line in Coconut source)


#: LaTeX's own names :: LaTeXC l => l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(usepackage)  #134 (line in Coconut source)


latex = comm0("LaTeX")  #144 (line in Coconut source)
laTeX2 = comm0("LaTeX")  #145 (line in Coconut source)
laTeXe = comm0("LaTeXe")  #146 (line in Coconut source)
tex = comm0("TeX")  #147 (line in Coconut source)
today = comm0("today")  #148 (line in Coconut source)
thePage = comm0("thepage")  #149 (line in Coconut source)


# Sections:


#: document, abstract :: LaTeXC l => l -> l
document = environment("document")  #156 (line in Coconut source)
abstract = environment("abstract")  #157 (line in Coconut source)

#: part, chapter, ... :: LaTeXC l => l -> l (and section_ is Haskell's section', without a number)
part = command("part")  #160 (line in Coconut source)
chapter = command("chapter")  #161 (line in Coconut source)
section = command("section")  #162 (line in Coconut source)
section_ = command("section*")  #163 (line in Coconut source)
subsection = command("subsection")  #164 (line in Coconut source)
subsection_ = command("subsection*")  #165 (line in Coconut source)
subsubsection = command("subsubsection")  #166 (line in Coconut source)
subsubsection_ = command("subsubsection*")  #167 (line in Coconut source)
paragraph = command("paragraph")  #168 (line in Coconut source)
subparagraph = command("subparagraph")  #169 (line in Coconut source)


# Lists and blocks:


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut.typing.overload  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def item(name: Maybe[Inline]) -> LaTeX:  #175 (line in Coconut source)
        """
    item :: LaTeXC l => Maybe l -> l
    -- what starts an item of a list, which can have its own label
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    @_coconut.typing.overload  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def item(name: Maybe[Inside]) -> LaTeXT[T.Any, Unit]:  #175 (line in Coconut source)
        """
    item :: LaTeXC l => Maybe l -> l
    -- what starts an item of a list, which can have its own label
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def item(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    item :: LaTeXC l => Maybe l -> l
    -- what starts an item of a list, which can have its own label
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('0 name')  #175 (line in Coconut source)
    def item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    item :: LaTeXC l => Maybe l -> l
    -- what starts an item of a list, which can have its own label
    """  #175 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_2:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #182 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_3  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                name = _coconut_match_set_name_name  #182 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(  #182 (line in Coconut source)
                    commS("item "), _coconut_lambda_partial(liftL, lambda l: TeXComm("item", (OptArg(l),))), name)  #183 (line in Coconut source)


        #: enumerate, itemize, ... :: LaTeXC l => l -> l

        if _coconut_match_check_2 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def item', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




enumerate = environment("enumerate")  #188 (line in Coconut source)
itemize = environment("itemize")  #189 (line in Coconut source)
description = environment("description")  #190 (line in Coconut source)
flushleft = environment("flushleft")  #191 (line in Coconut source)
flushright = environment("flushright")  #192 (line in Coconut source)
center = environment("center")  #193 (line in Coconut source)
quote = environment("quote")  #194 (line in Coconut source)
verse = environment("verse")  #195 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut.typing.overload  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def minipage(pos: Maybe[Pos], width: Inline, *ls: Inline) -> LaTeX:  #198 (line in Coconut source)
        """
    minipage :: LaTeXC l => Maybe Pos -> l -> l -> l
    -- minipage(position, width, what's in it)
    """  #198 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #198 (line in Coconut source)
    @_coconut.typing.overload  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def minipage(pos: Maybe[Pos], width: Inside, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #198 (line in Coconut source)
        """
    minipage :: LaTeXC l => Maybe Pos -> l -> l -> l
    -- minipage(position, width, what's in it)
    """  #198 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def minipage(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """
    minipage :: LaTeXC l => Maybe Pos -> l -> l -> l
    -- minipage(position, width, what's in it)
    """  #198 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('0 pos, width, *ls')  #198 (line in Coconut source)
    def minipage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """
    minipage :: LaTeXC l => Maybe Pos -> l -> l -> l
    -- minipage(position, width, what's in it)
    """  #198 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_3:  #205 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #205 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pos")  #205 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #205 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_4  #205 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_5  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_3 = True  #205 (line in Coconut source)
            if _coconut_match_check_3:  #205 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #205 (line in Coconut source)
                width = _coconut_match_set_name_width  #205 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #205 (line in Coconut source)

                @_coconut_tco  #205 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #205 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
                    if TYPE_CHECKING:  #205 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut.unmatched  #205 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut.unmatched  #205 (line in Coconut source)
                        width = _coconut.unmatched  #205 (line in Coconut source)
                        ls = _coconut.unmatched  #205 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #205 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((width,) + ls)', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #205 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) >= 1)):  #205 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((width,) + ls)', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_6[0]  #205 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.tuple(_coconut_match_temp_6)[1:]  #205 (line in Coconut source)
                    _coconut_match_set_name_ls = _coconut_match_temp_7  #205 (line in Coconut source)
                    if _coconut_match_kwargs:  #205 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((width,) + ls)', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
                    width = _coconut_match_set_name_width  #205 (line in Coconut source)
                    ls = _coconut_match_set_name_ls  #205 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #205 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((width,) + ls)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)
                    return _coconut_tail_call_of(TeXEnv)(  #206 (line in Coconut source)
                            "minipage", (*_optional(pos), FixArg(width)), joined(ls))  #207 (line in Coconut source)

                return _coconut_tail_call_of(liftListL)((_coconut_lambda_0), (width, *ls))  #205 (line in Coconut source)



        if _coconut_match_check_3 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def minipage', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)




if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut.typing.overload  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def figure(pos: Maybe[Pos], *ls: Inline) -> LaTeX:  #213 (line in Coconut source)
        """
    figure :: LaTeXC l => Maybe Pos -> l -> l
    """  #213 (line in Coconut source)

        return _environment_with("figure", _optional(pos), ls)  #219 (line in Coconut source)


    @_coconut.typing.overload  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def figure(pos: Maybe[Pos], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #213 (line in Coconut source)
        """
    figure :: LaTeXC l => Maybe Pos -> l -> l
    """  #213 (line in Coconut source)

        return _environment_with("figure", _optional(pos), ls)  #219 (line in Coconut source)


    @_coconut_tco  #213 (line in Coconut source)
    def figure(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """
    figure :: LaTeXC l => Maybe Pos -> l -> l
    """  #213 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('0 pos, *ls')  #213 (line in Coconut source)
    def figure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """
    figure :: LaTeXC l => Maybe Pos -> l -> l
    """  #213 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        if not _coconut_match_check_4:  #219 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("pos" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #219 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pos")  #219 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_8  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_4 = True  #219 (line in Coconut source)
            if _coconut_match_check_4:  #219 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #219 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #219 (line in Coconut source)

                return _coconut_tail_call_of(_environment_with)("figure", _optional(pos), ls)  #219 (line in Coconut source)



        if _coconut_match_check_4 is False:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def figure', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)




if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut.typing.overload  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def table(positions: _coconut.typing.Sequence[Pos], *ls: Inline) -> LaTeX:  #222 (line in Coconut source)
        """
    table :: LaTeXC l => [Pos] -> l -> l
    -- with the places it can go, or [] for wherever LaTeX likes
    """  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
    @_coconut.typing.overload  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def table(positions: _coconut.typing.Sequence[Pos], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #222 (line in Coconut source)
        """
    table :: LaTeXC l => [Pos] -> l -> l
    -- with the places it can go, or [] for wherever LaTeX likes
    """  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def table(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """
    table :: LaTeXC l => [Pos] -> l -> l
    -- with the places it can go, or [] for wherever LaTeX likes
    """  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('0 positions, *ls')  #222 (line in Coconut source)
    def table(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """
    table :: LaTeXC l => [Pos] -> l -> l
    -- with the places it can go, or [] for wherever LaTeX likes
    """  #222 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_5:  #229 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("positions" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #229 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("positions")  #229 (line in Coconut source)
                _coconut_match_set_name_positions = _coconut_match_temp_9  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_5 = True  #229 (line in Coconut source)
            if _coconut_match_check_5:  #229 (line in Coconut source)
                positions = _coconut_match_set_name_positions  #229 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #229 (line in Coconut source)

                return _coconut_tail_call_of(_environment_with)(  #229 (line in Coconut source)
                    "table",  #230 (line in Coconut source)
                    (OptArg(TeXRaw(renderAppend(positions))),) if positions else (),  #231 (line in Coconut source)
                    ls)  #232 (line in Coconut source)


        # Classes:



        if _coconut_match_check_5 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def table', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




class _coconut_union_PaperType(_coconut.union_base):  #239 (line in Coconut source)
    """
    data PaperType = A0 | ... | A6 | B0 | ... | B6 | Letter | Executive | Legal
    """  #242 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[A0], _coconut.typing.Type[A1], _coconut.typing.Type[A2], _coconut.typing.Type[A3], _coconut.typing.Type[A4], _coconut.typing.Type[A5], _coconut.typing.Type[A6], _coconut.typing.Type[B0], _coconut.typing.Type[B1], _coconut.typing.Type[B2], _coconut.typing.Type[B3], _coconut.typing.Type[B4], _coconut.typing.Type[B5], _coconut.typing.Type[B6], _coconut.typing.Type[Letter], _coconut.typing.Type[Executive], _coconut.typing.Type[Legal]], ...]]'  #239 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PaperType]]'  #239 (line in Coconut source)
    else:  #239 (line in Coconut source)
        _coconut_union_variants = ('A0', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'B0', 'B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'Letter', 'Executive', 'Legal')  #239 (line in Coconut source)

    def __render__(self: PaperType) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #262 (line in Coconut source)
        return type(self).__name__  #262 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #239 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PaperType = _coconut.class_named(_coconut_py_str('PaperType'))(_coconut_union_PaperType)  #239 (line in Coconut source)
class A0(_coconut_union_PaperType, _coconut.collections.namedtuple("A0", ()), _coconut.union_variant):  #243 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    _coconut_is_data = True  #243 (line in Coconut source)
    __match_args__ = ()  #243 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #243 (line in Coconut source)
    def __eq__(self, other):  #243 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #243 (line in Coconut source)
    def __hash__(self):  #243 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #243 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #243 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #243 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #243 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #243 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #243 (line in Coconut source)

class A1(_coconut_union_PaperType, _coconut.collections.namedtuple("A1", ()), _coconut.union_variant):  #244 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ()  #244 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)

class A2(_coconut_union_PaperType, _coconut.collections.namedtuple("A2", ()), _coconut.union_variant):  #245 (line in Coconut source)
    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ()  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)

class A3(_coconut_union_PaperType, _coconut.collections.namedtuple("A3", ()), _coconut.union_variant):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ()  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)

class A4(_coconut_union_PaperType, _coconut.collections.namedtuple("A4", ()), _coconut.union_variant):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ()  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)

class A5(_coconut_union_PaperType, _coconut.collections.namedtuple("A5", ()), _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ()  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)

class A6(_coconut_union_PaperType, _coconut.collections.namedtuple("A6", ()), _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ()  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)

class B0(_coconut_union_PaperType, _coconut.collections.namedtuple("B0", ()), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ()  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)

class B1(_coconut_union_PaperType, _coconut.collections.namedtuple("B1", ()), _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ()  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)

class B2(_coconut_union_PaperType, _coconut.collections.namedtuple("B2", ()), _coconut.union_variant):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ()  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)

class B3(_coconut_union_PaperType, _coconut.collections.namedtuple("B3", ()), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ()  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

class B4(_coconut_union_PaperType, _coconut.collections.namedtuple("B4", ()), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ()  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)

class B5(_coconut_union_PaperType, _coconut.collections.namedtuple("B5", ()), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ()  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)

class B6(_coconut_union_PaperType, _coconut.collections.namedtuple("B6", ()), _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ()  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)

class Letter(_coconut_union_PaperType, _coconut.collections.namedtuple("Letter", ()), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ()  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)

class Executive(_coconut_union_PaperType, _coconut.collections.namedtuple("Executive", ()), _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ()  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)

class Legal(_coconut_union_PaperType, _coconut.collections.namedtuple("Legal", ()), _coconut.union_variant):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ()  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)


if TYPE_CHECKING:  #239 (line in Coconut source)
    PaperType: _coconut.typing.TypeAlias = A0 | A1 | A2 | A3 | A4 | A5 | A6 | B0 | B1 | B2 | B3 | B4 | B5 | B6 | Letter | Executive | Legal  #239 (line in Coconut source)
else:  #239 (line in Coconut source)
    _coconut_union_PaperType.__union_variants__ = (A0, A1, A2, A3, A4, A5, A6, B0, B1, B2, B3, B4, B5, B6, Letter, Executive, Legal)  #239 (line in Coconut source)
    _coconut_union_PaperType.__union__ = _coconut_union_PaperType  #239 (line in Coconut source)
    PaperType = _coconut_union_PaperType  #239 (line in Coconut source)

class _coconut_union_ClassOption(_coconut.union_base):  #265 (line in Coconut source)
    """
    data ClassOption = Draft | TitlePage | NoTitlePage | OneColumn | TwoColumn | OneSide | TwoSide | Landscape
                     | OpenRight | OpenAny | Fleqn | Leqno | FontSize Measure | Paper PaperType | CustomOption String
    """  #269 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    if TYPE_CHECKING:  #265 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Draft], _coconut.typing.Type[TitlePage], _coconut.typing.Type[NoTitlePage], _coconut.typing.Type[OneColumn], _coconut.typing.Type[TwoColumn], _coconut.typing.Type[OneSide], _coconut.typing.Type[TwoSide], _coconut.typing.Type[Landscape], _coconut.typing.Type[OpenRight], _coconut.typing.Type[OpenAny], _coconut.typing.Type[Fleqn], _coconut.typing.Type[Leqno], _coconut.typing.Type[FontSize], _coconut.typing.Type[Paper], _coconut.typing.Type[CustomOption]], ...]]'  #265 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClassOption]]'  #265 (line in Coconut source)
    else:  #265 (line in Coconut source)
        _coconut_union_variants = ('Draft', 'TitlePage', 'NoTitlePage', 'OneColumn', 'TwoColumn', 'OneSide', 'TwoSide', 'Landscape', 'OpenRight', 'OpenAny', 'Fleqn', 'Leqno', 'FontSize', 'Paper', 'CustomOption')  #265 (line in Coconut source)

    @_coconut_tco  #287 (line in Coconut source)
    def __render__(self: ClassOption) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #287 (line in Coconut source)
        return _coconut_tail_call_of(_render_option)(self)  #287 (line in Coconut source)


    @staticmethod  #289 (line in Coconut source)
    def __fromString__(s: str) -> ClassOption:  #290 (line in Coconut source)
        return CustomOption(s)  #290 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #265 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClassOption = _coconut.class_named(_coconut_py_str('ClassOption'))(_coconut_union_ClassOption)  #265 (line in Coconut source)
class Draft(_coconut_union_ClassOption, _coconut.collections.namedtuple("Draft", ()), _coconut.union_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ()  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)

class TitlePage(_coconut_union_ClassOption, _coconut.collections.namedtuple("TitlePage", ()), _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ()  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)

class NoTitlePage(_coconut_union_ClassOption, _coconut.collections.namedtuple("NoTitlePage", ()), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ()  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)

class OneColumn(_coconut_union_ClassOption, _coconut.collections.namedtuple("OneColumn", ()), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ()  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)

class TwoColumn(_coconut_union_ClassOption, _coconut.collections.namedtuple("TwoColumn", ()), _coconut.union_variant):  #274 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ()  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)

class OneSide(_coconut_union_ClassOption, _coconut.collections.namedtuple("OneSide", ()), _coconut.union_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ()  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)

class TwoSide(_coconut_union_ClassOption, _coconut.collections.namedtuple("TwoSide", ()), _coconut.union_variant):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ()  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)

class Landscape(_coconut_union_ClassOption, _coconut.collections.namedtuple("Landscape", ()), _coconut.union_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ()  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)

class OpenRight(_coconut_union_ClassOption, _coconut.collections.namedtuple("OpenRight", ()), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ()  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)

class OpenAny(_coconut_union_ClassOption, _coconut.collections.namedtuple("OpenAny", ()), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ()  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)

class Fleqn(_coconut_union_ClassOption, _coconut.collections.namedtuple("Fleqn", ()), _coconut.union_variant):  #280 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ()  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)

class Leqno(_coconut_union_ClassOption, _coconut.collections.namedtuple("Leqno", ()), _coconut.union_variant):  #281 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ()  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)

class FontSize(_coconut_union_ClassOption, _coconut.NamedTuple("FontSize", [("size", 'Measure')]), _coconut.union_variant):  #282 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ('size',)  #282 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #282 (line in Coconut source)
    def __eq__(self, other):  #282 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #282 (line in Coconut source)
    def __hash__(self):  #282 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #282 (line in Coconut source)
    if not TYPE_CHECKING:  #282 (line in Coconut source)
        size: Measure  #282 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #282 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #282 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #282 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #282 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #282 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #282 (line in Coconut source)
class Paper(_coconut_union_ClassOption, _coconut.NamedTuple("Paper", [("paper", 'PaperType')]), _coconut.union_variant):  #283 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('paper',)  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        paper: PaperType  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paper,) = _coconut.data_field_getters(1)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paper',))  #283 (line in Coconut source)
class CustomOption(_coconut_union_ClassOption, _coconut.NamedTuple("CustomOption", [("option", 'str')]), _coconut.union_variant):  #284 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('option',)  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        option: str  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (option,) = _coconut.data_field_getters(1)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('option',))  #284 (line in Coconut source)

if TYPE_CHECKING:  #265 (line in Coconut source)
    ClassOption: _coconut.typing.TypeAlias = Draft | TitlePage | NoTitlePage | OneColumn | TwoColumn | OneSide | TwoSide | Landscape | OpenRight | OpenAny | Fleqn | Leqno | FontSize | Paper | CustomOption  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    _coconut_union_ClassOption.__union_variants__ = (Draft, TitlePage, NoTitlePage, OneColumn, TwoColumn, OneSide, TwoSide, Landscape, OpenRight, OpenAny, Fleqn, Leqno, FontSize, Paper, CustomOption)  #265 (line in Coconut source)
    _coconut_union_ClassOption.__union__ = _coconut_union_ClassOption  #265 (line in Coconut source)
    ClassOption = _coconut_union_ClassOption  #265 (line in Coconut source)

if TYPE_CHECKING:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    def _render_option(option: ClassOption) -> str:  #293 (line in Coconut source)

        if _coconut.isinstance(option, FontSize):  #295 (line in Coconut source)
            size = option.size  #295 (line in Coconut source)
            return render(size)  #295 (line in Coconut source)
        if _coconut.isinstance(option, Paper):  #296 (line in Coconut source)
            paper = option.paper  #296 (line in Coconut source)
            return render(paper).lower() + "paper"  #296 (line in Coconut source)
        if _coconut.isinstance(option, CustomOption):  #297 (line in Coconut source)
            s = option.option  #297 (line in Coconut source)
            return s  #297 (line in Coconut source)
        return type(option).__name__.lower()  #298 (line in Coconut source)


#: customopt :: String -> ClassOption
else:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    @_coconut_match_params('0 option', {"option": 'ClassOption', "return": 'str'})  #293 (line in Coconut source)
    def _render_option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #293 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #293 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #293 (line in Coconut source)
        if not _coconut_match_check_6:  #295 (line in Coconut source)
            if _coconut_match_args_len == 1:  #295 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #295 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, FontSize):  #295 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is FontSize and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, FontSize, 'FontSize', 1)  #295 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #295 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_11[0]  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_6 = True  #295 (line in Coconut source)
            if _coconut_match_check_6:  #295 (line in Coconut source)
                size = _coconut_match_set_name_size  #295 (line in Coconut source)

                return _coconut_tail_call_of(render)(size)  #295 (line in Coconut source)

        if not _coconut_match_check_6:  #296 (line in Coconut source)
            if _coconut_match_args_len == 1:  #296 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #296 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Paper):  #296 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Paper and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Paper, 'Paper', 1)  #296 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #296 (line in Coconut source)
                        _coconut_match_set_name_paper = _coconut_match_temp_13[0]  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_6 = True  #296 (line in Coconut source)
            if _coconut_match_check_6:  #296 (line in Coconut source)
                paper = _coconut_match_set_name_paper  #296 (line in Coconut source)

                return render(paper).lower() + "paper"  #296 (line in Coconut source)

        if not _coconut_match_check_6:  #297 (line in Coconut source)
            if _coconut_match_args_len == 1:  #297 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, CustomOption):  #297 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is CustomOption and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, CustomOption, 'CustomOption', 1)  #297 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #297 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_15[0]  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_6 = True  #297 (line in Coconut source)
            if _coconut_match_check_6:  #297 (line in Coconut source)
                s = _coconut_match_set_name_s  #297 (line in Coconut source)

                return s  #297 (line in Coconut source)

        if not _coconut_match_check_6:  #298 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #298 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_16  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_6 = True  #298 (line in Coconut source)
            if _coconut_match_check_6:  #298 (line in Coconut source)
                option = _coconut_match_set_name_option  #298 (line in Coconut source)

                return _coconut_tail_call_of(type(option).__name__.lower)()  #298 (line in Coconut source)




        if _coconut_match_check_6 is False:  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_option', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)




customopt = CustomOption  #302 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def documentclass(options: _coconut.typing.Iterable[(_coconut.typing.Union[str, ClassOption])], name: ClassName) -> LaTeX:  #305 (line in Coconut source)
    """
    documentclass :: LaTeXC l => [ClassOption] -> ClassName -> l
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)(  #309 (line in Coconut source)
        "documentclass", (  #310 (line in Coconut source)
            MOptArg(tuple(  #312 (line in Coconut source)
                (TeXRaw(x if (_coconut.isinstance)(x, str) else render(x)) for x in options))),  #313 (line in Coconut source)
            FixArg(TeXRaw(name))))  #315 (line in Coconut source)


#: article, proc, ... :: ClassName
if not TYPE_CHECKING: _coconut_lazy_annotate_def(documentclass)  #305 (line in Coconut source)


article = "article"  #321 (line in Coconut source)
proc = "proc"  #322 (line in Coconut source)
minimal = "minimal"  #323 (line in Coconut source)
report = "report"  #324 (line in Coconut source)
book = "book"  #325 (line in Coconut source)
slides = "slides"  #326 (line in Coconut source)

#: a0paper, a1paper, ... :: ClassOption
a0paper: ClassOption = Paper(A0())  #329 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #329 (line in Coconut source)
a1paper: ClassOption = Paper(A1())  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)
a2paper: ClassOption = Paper(A2())  #331 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #331 (line in Coconut source)
a3paper: ClassOption = Paper(A3())  #332 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #332 (line in Coconut source)
a4paper: ClassOption = Paper(A4())  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)
a5paper: ClassOption = Paper(A5())  #334 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #334 (line in Coconut source)
a6paper: ClassOption = Paper(A6())  #335 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #335 (line in Coconut source)
b0paper: ClassOption = Paper(B0())  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)
b1paper: ClassOption = Paper(B1())  #337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #337 (line in Coconut source)
b2paper: ClassOption = Paper(B2())  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)
b3paper: ClassOption = Paper(B3())  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)
b4paper: ClassOption = Paper(B4())  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)
b5paper: ClassOption = Paper(B5())  #341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #341 (line in Coconut source)
b6paper: ClassOption = Paper(B6())  #342 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)
letterpaper: ClassOption = Paper(Letter())  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)
executivepaper: ClassOption = Paper(Executive())  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)
legalpaper: ClassOption = Paper(Legal())  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #345 (line in Coconut source)

#: draft, titlepage, ... :: ClassOption
draft: ClassOption = Draft()  #348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #348 (line in Coconut source)
titlepage: ClassOption = TitlePage()  #349 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #349 (line in Coconut source)
notitlepage: ClassOption = NoTitlePage()  #350 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #350 (line in Coconut source)
onecolumn: ClassOption = OneColumn()  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)
twocolumn: ClassOption = TwoColumn()  #352 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #352 (line in Coconut source)
oneside: ClassOption = OneSide()  #353 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #353 (line in Coconut source)
twoside: ClassOption = TwoSide()  #354 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #354 (line in Coconut source)
landscape: ClassOption = Landscape()  #355 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #355 (line in Coconut source)
openright: ClassOption = OpenRight()  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #356 (line in Coconut source)
openany: ClassOption = OpenAny()  #357 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #357 (line in Coconut source)
fleqn: ClassOption = Fleqn()  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #358 (line in Coconut source)
leqno: ClassOption = Leqno()  #359 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #359 (line in Coconut source)


# Pages:


#: pagenumbering :: LaTeXC l => l -> l
pagenumbering = command("pagenumbering")  #366 (line in Coconut source)

#: the styles of pagenumbering: roman_ is Roman, and alph_ is Alph
arabic = raw("arabic")  #369 (line in Coconut source)
roman = raw("roman")  #370 (line in Coconut source)
roman_ = raw("Roman")  #371 (line in Coconut source)
alph = raw("alph")  #372 (line in Coconut source)
alph_ = raw("Alph")  #373 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def pagestyle(style: PageStyle) -> LaTeX:  #376 (line in Coconut source)
    """
    pagestyle :: LaTeXC l => PageStyle -> l
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("pagestyle", (FixArg(TeXRaw(style)),))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pagestyle)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def thispagestyle(style: PageStyle) -> LaTeX:  #383 (line in Coconut source)
    """
    thispagestyle :: LaTeXC l => PageStyle -> l
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("thispagestyle", (FixArg(TeXRaw(style)),))  #387 (line in Coconut source)


#: plain, headings, ... :: PageStyle
if not TYPE_CHECKING: _coconut_lazy_annotate_def(thispagestyle)  #383 (line in Coconut source)


plain = "plain"  #391 (line in Coconut source)
headings = "headings"  #392 (line in Coconut source)
empty: PageStyle = "empty"  #393 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #393 (line in Coconut source)
myheadings = "myheadings"  #394 (line in Coconut source)

#: markboth :: LaTeXC l => l -> l -> l
markboth = command2("markboth")  #397 (line in Coconut source)

#: markright :: LaTeXC l => l -> l
markright = command("markright")  #400 (line in Coconut source)


# Breaking lines and pages:


#: lnbk, lnbk_ :: LaTeXC l => l -- a new line, and one that doesn't start a new page
lnbk: LaTeX = TeXLineBreak(nothing, False)  #407 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #407 (line in Coconut source)
lnbk_: LaTeX = TeXLineBreak(nothing, True)  #408 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #408 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def lnbkspc(space: Measure) -> LaTeX:  #411 (line in Coconut source)
    """
    lnbkspc :: LaTeXC l => Measure -> l
    -- lnbk, with more space
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(TeXLineBreak)(Just(space), False)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnbkspc)  #411 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def lnbkspc_(space: Measure) -> LaTeX:  #419 (line in Coconut source)
    """
    lnbkspc_ :: LaTeXC l => Measure -> l
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(TeXLineBreak)(Just(space), True)  #423 (line in Coconut source)


#: hyp :: LaTeXC l => l -- where a word can be split
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnbkspc_)  #419 (line in Coconut source)


hyp = commS("-")  #427 (line in Coconut source)

#: newline, newpage, ... :: LaTeXC l => l
newline = comm0("newline")  #430 (line in Coconut source)
par = comm0("par")  #431 (line in Coconut source)
newpage = comm0("newpage")  #432 (line in Coconut source)
clearpage = comm0("clearpage")  #433 (line in Coconut source)
cleardoublepage = comm0("cleardoublepage")  #434 (line in Coconut source)


if TYPE_CHECKING:  #437 (line in Coconut source)
    @_coconut.typing.overload  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    def linebreak(*ls: Inline) -> LaTeX:  #437 (line in Coconut source)
        """
    linebreak :: LaTeXC l => l -> l
    -- with how much, from 0 to 4
    """  #437 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #437 (line in Coconut source)
    @_coconut.typing.overload  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    def linebreak(*ls: Inside) -> LaTeXT[T.Any, Unit]:  #437 (line in Coconut source)
        """
    linebreak :: LaTeXC l => l -> l
    -- with how much, from 0 to 4
    """  #437 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    def linebreak(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #437 (line in Coconut source)
        """
    linebreak :: LaTeXC l => l -> l
    -- with how much, from 0 to 4
    """  #437 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #437 (line in Coconut source)
else:  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    @_coconut_match_params('0 *ls')  #437 (line in Coconut source)
    def linebreak(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #437 (line in Coconut source)
        """
    linebreak :: LaTeXC l => l -> l
    -- with how much, from 0 to 4
    """  #437 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #437 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #437 (line in Coconut source)

        if not _coconut_match_check_7:  #444 (line in Coconut source)
            _coconut_match_set_name_ls = _coconut_match_args[0:]  #444 (line in Coconut source)
            if not _coconut_match_kwargs:  #444 (line in Coconut source)
                _coconut_match_check_7 = True  #444 (line in Coconut source)
            if _coconut_match_check_7:  #444 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #444 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(lambda l: TeXComm("linebreak", (OptArg(l),)), *ls)  #444 (line in Coconut source)



        if _coconut_match_check_7 is False:  #437 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def linebreak', _coconut_match_args, _coconut_match_kwargs)  #437 (line in Coconut source)




if TYPE_CHECKING:  #447 (line in Coconut source)
    @_coconut.typing.overload  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def nolinebreak(*ls: Inline) -> LaTeX:  #447 (line in Coconut source)
        """
    nolinebreak :: LaTeXC l => l -> l
    -- with how much, from 0 to 4
    """  #447 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #447 (line in Coconut source)
    @_coconut.typing.overload  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def nolinebreak(*ls: Inside) -> LaTeXT[T.Any, Unit]:  #447 (line in Coconut source)
        """
    nolinebreak :: LaTeXC l => l -> l
    -- with how much, from 0 to 4
    """  #447 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def nolinebreak(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)
        """
    nolinebreak :: LaTeXC l => l -> l
    -- with how much, from 0 to 4
    """  #447 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #447 (line in Coconut source)
else:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    @_coconut_match_params('0 *ls')  #447 (line in Coconut source)
    def nolinebreak(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)
        """
    nolinebreak :: LaTeXC l => l -> l
    -- with how much, from 0 to 4
    """  #447 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #447 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

        if not _coconut_match_check_8:  #454 (line in Coconut source)
            _coconut_match_set_name_ls = _coconut_match_args[0:]  #454 (line in Coconut source)
            if not _coconut_match_kwargs:  #454 (line in Coconut source)
                _coconut_match_check_8 = True  #454 (line in Coconut source)
            if _coconut_match_check_8:  #454 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #454 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(lambda l: TeXComm("nolinebreak", (OptArg(l),)), *ls)  #454 (line in Coconut source)



        if _coconut_match_check_8 is False:  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nolinebreak', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)




@_coconut_tco  #457 (line in Coconut source)
def pagebreak(much: Maybe[Inline]) -> LaTeX:  #457 (line in Coconut source)
    """
    pagebreak :: LaTeXC l => Maybe l -> l
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(_command_maybe)("pagebreak", much)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pagebreak)  #457 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def nopagebreak(much: Maybe[Inline]) -> LaTeX:  #464 (line in Coconut source)
    """
    nopagebreak :: LaTeXC l => Maybe l -> l
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(_command_maybe)("nopagebreak", much)  #468 (line in Coconut source)


#: hyphenation, mbox, fbox :: LaTeXC l => l -> l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(nopagebreak)  #464 (line in Coconut source)


hyphenation = command("hyphenation")  #472 (line in Coconut source)
mbox = command("mbox")  #473 (line in Coconut source)
fbox = command("fbox")  #474 (line in Coconut source)


# Text:


#: ldots, vdots, ddots :: LaTeXC l => l
ldots = comm0("ldots")  #481 (line in Coconut source)
vdots = comm0("vdots")  #482 (line in Coconut source)
ddots = comm0("ddots")  #483 (line in Coconut source)


if TYPE_CHECKING:  #486 (line in Coconut source)
    @_coconut.typing.overload  #486 (line in Coconut source)
    @_coconut_tco  #486 (line in Coconut source)
    def qts(*ls: Inline) -> LaTeX:  #486 (line in Coconut source)
        """
    qts :: LaTeXC l => l -> l
    -- between quotes
    """  #486 (line in Coconut source)

        return liftListL(joined, (raw("``"), *ls, raw("''")))  #493 (line in Coconut source)


    #: centering, ... :: LaTeXC l => l
    @_coconut.typing.overload  #486 (line in Coconut source)
    @_coconut_tco  #486 (line in Coconut source)
    def qts(*ls: Inside) -> LaTeXT[T.Any, Unit]:  #486 (line in Coconut source)
        """
    qts :: LaTeXC l => l -> l
    -- between quotes
    """  #486 (line in Coconut source)

        return liftListL(joined, (raw("``"), *ls, raw("''")))  #493 (line in Coconut source)



    @_coconut_tco  #486 (line in Coconut source)
    def qts(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #486 (line in Coconut source)
        """
    qts :: LaTeXC l => l -> l
    -- between quotes
    """  #486 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #486 (line in Coconut source)
else:  #486 (line in Coconut source)
    @_coconut_tco  #486 (line in Coconut source)
    @_coconut_match_params('0 *ls')  #486 (line in Coconut source)
    def qts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #486 (line in Coconut source)
        """
    qts :: LaTeXC l => l -> l
    -- between quotes
    """  #486 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #486 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #486 (line in Coconut source)

        if not _coconut_match_check_9:  #493 (line in Coconut source)
            _coconut_match_set_name_ls = _coconut_match_args[0:]  #493 (line in Coconut source)
            if not _coconut_match_kwargs:  #493 (line in Coconut source)
                _coconut_match_check_9 = True  #493 (line in Coconut source)
            if _coconut_match_check_9:  #493 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #493 (line in Coconut source)

                return _coconut_tail_call_of(liftListL)(joined, (raw("``"), *ls, raw("''")))  #493 (line in Coconut source)




        if _coconut_match_check_9 is False:  #486 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def qts', _coconut_match_args, _coconut_match_kwargs)  #486 (line in Coconut source)




centering = comm0("centering")  #497 (line in Coconut source)
raggedleft = comm0("raggedleft")  #498 (line in Coconut source)
raggedright = comm0("raggedright")  #499 (line in Coconut source)
footnotemark = comm0("footnotemark")  #500 (line in Coconut source)

#: footnote, footnotetext, stepcounter :: LaTeXC l => l -> l
footnote = command("footnote")  #503 (line in Coconut source)
footnotetext = command("footnotetext")  #504 (line in Coconut source)
stepcounter = command("stepcounter")  #505 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def addtocounter(name: str, n: int) -> LaTeX:  #508 (line in Coconut source)
    """
    addtocounter :: LaTeXC l => String -> Int -> l
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("addtocounter", (FixArg(toLaTeXC(name)), _fixed(n)))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addtocounter)  #508 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def linespread(x: float) -> LaTeX:  #515 (line in Coconut source)
    """
    linespread :: LaTeXC l => Float -> l
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("linespread", (_fixed(x),))  #519 (line in Coconut source)


#: baselineskip, indent, ... :: LaTeXC l => l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(linespread)  #515 (line in Coconut source)


baselineskip = comm0("baselineskip")  #523 (line in Coconut source)
indent = comm0("indent")  #524 (line in Coconut source)
noindent = comm0("noindent")  #525 (line in Coconut source)
quad = comm0("quad")  #526 (line in Coconut source)
qquad = comm0("qquad")  #527 (line in Coconut source)
hfill = comm0("hfill")  #528 (line in Coconut source)
vfill = comm0("vfill")  #529 (line in Coconut source)
dotfill = comm0("dotfill")  #530 (line in Coconut source)
hrulefill = comm0("hrulefill")  #531 (line in Coconut source)
textwidth = comm0("textwidth")  #532 (line in Coconut source)
textheight = comm0("textheight")  #533 (line in Coconut source)
linewidth = comm0("linewidth")  #534 (line in Coconut source)
smallskip = comm0("smallskip")  #535 (line in Coconut source)
medskip = comm0("medskip")  #536 (line in Coconut source)
bigskip = comm0("bigskip")  #537 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def hspace(size: Measure) -> LaTeX:  #540 (line in Coconut source)
    """
    hspace :: LaTeXC l => Measure -> l
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("hspace", (_fixed(size),))  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspace)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def hspace_(size: Measure) -> LaTeX:  #547 (line in Coconut source)
    """
    hspace_ :: LaTeXC l => Measure -> l
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("hspace*", (_fixed(size),))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspace_)  #547 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def stretch(size: float) -> LaTeX:  #554 (line in Coconut source)
    """
    stretch :: LaTeXC l => Double -> l
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("stretch", (_fixed(size),))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stretch)  #554 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def vspace(size: Measure) -> LaTeX:  #561 (line in Coconut source)
    """
    vspace :: LaTeXC l => Measure -> l
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("vspace", (_fixed(size),))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vspace)  #561 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def vspace_(size: Measure) -> LaTeX:  #568 (line in Coconut source)
    """
    vspace_ :: LaTeXC l => Measure -> l
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("vspace*", (_fixed(size),))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vspace_)  #568 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def addvspace(size: Measure) -> LaTeX:  #575 (line in Coconut source)
    """
    addvspace :: LaTeXC l => Measure -> l
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("addvspace", (_fixed(size),))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addvspace)  #575 (line in Coconut source)


if TYPE_CHECKING:  #582 (line in Coconut source)
    @_coconut.typing.overload  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def protect(*ls: Inline) -> LaTeX:  #582 (line in Coconut source)
        """
    protect :: LaTeXC l => l -> l
    """  #582 (line in Coconut source)

        return liftListL(joined, (commS("protect"), *ls))  #588 (line in Coconut source)


    @_coconut.typing.overload  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def protect(*ls: Inside) -> LaTeXT[T.Any, Unit]:  #582 (line in Coconut source)
        """
    protect :: LaTeXC l => l -> l
    """  #582 (line in Coconut source)

        return liftListL(joined, (commS("protect"), *ls))  #588 (line in Coconut source)


    @_coconut_tco  #582 (line in Coconut source)
    def protect(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #582 (line in Coconut source)
        """
    protect :: LaTeXC l => l -> l
    """  #582 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #582 (line in Coconut source)
else:  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    @_coconut_match_params('0 *ls')  #582 (line in Coconut source)
    def protect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #582 (line in Coconut source)
        """
    protect :: LaTeXC l => l -> l
    """  #582 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #582 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #582 (line in Coconut source)

        if not _coconut_match_check_10:  #588 (line in Coconut source)
            _coconut_match_set_name_ls = _coconut_match_args[0:]  #588 (line in Coconut source)
            if not _coconut_match_kwargs:  #588 (line in Coconut source)
                _coconut_match_check_10 = True  #588 (line in Coconut source)
            if _coconut_match_check_10:  #588 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #588 (line in Coconut source)

                return _coconut_tail_call_of(liftListL)(joined, (commS("protect"), *ls))  #588 (line in Coconut source)



        if _coconut_match_check_10 is False:  #582 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def protect', _coconut_match_args, _coconut_match_kwargs)  #582 (line in Coconut source)




@_coconut_tco  #591 (line in Coconut source)
def verbatim(text: str) -> LaTeX:  #591 (line in Coconut source)
    """
    verbatim :: LaTeXC l => Text -> l
    -- an environment that shows text just as it's written
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(TeXEnv)("verbatim", (), TeXRaw(text))  #596 (line in Coconut source)


#: what can be around \\verb's text, if it isn't in it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbatim)  #591 (line in Coconut source)


_DELIMITERS = "`'\"|=-~$#+/!^_;:,.0123456789ABab"  #600 (line in Coconut source)


if TYPE_CHECKING:  #603 (line in Coconut source)
    @_coconut_tco  #603 (line in Coconut source)
    def verb(text: str) -> LaTeX:  #603 (line in Coconut source)
        """
    verb :: LaTeXC l => Text -> l
    -- the same, in a line
    """  #603 (line in Coconut source)

        _coconut_match_to_0 = (c for c in _DELIMITERS if c not in text)  #607 (line in Coconut source)
        _coconut_match_check_11 = False  #607 (line in Coconut source)
        if TYPE_CHECKING:  #607 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #607 (line in Coconut source)
            end = _coconut.unmatched  #607 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0)):  #607 (line in Coconut source)
            _coconut_match_temp_17 = _coconut.tuple(_coconut.itertools.islice(_coconut_match_to_0, 1))  #607 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_17) >= 1:  #607 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_17[0]  #607 (line in Coconut source)
                _coconut_match_check_11 = True  #607 (line in Coconut source)
        if _coconut_match_check_11:  #607 (line in Coconut source)
            end = _coconut_match_set_name_end  #607 (line in Coconut source)
        if _coconut_match_check_11:  #607 (line in Coconut source)
            return raw(fr"\verb{end}{text}{end}")  #611 (line in Coconut source)
        half = len(text) // 2  #612 (line in Coconut source)
        return joined([verb(text[:half]), verb(text[half:])])  #613 (line in Coconut source)


# Fonts:


#: underline, emph, textbf, ... :: LaTeXC l => l -> l
else:  #603 (line in Coconut source)
    @_coconut_tco  #603 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": 'str', "return": 'LaTeX'})  #603 (line in Coconut source)
    def verb(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #603 (line in Coconut source)
        """
    verb :: LaTeXC l => Text -> l
    -- the same, in a line
    """  #603 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #603 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #603 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #603 (line in Coconut source)
        if not _coconut_match_check_12:  #609 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #609 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #609 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_18  #609 (line in Coconut source)
                if not _coconut_match_kwargs:  #609 (line in Coconut source)
                    _coconut_match_check_12 = True  #609 (line in Coconut source)
            if _coconut_match_check_12:  #609 (line in Coconut source)
                text = _coconut_match_set_name_text  #609 (line in Coconut source)

                _coconut_match_to_0 = (c for c in _DELIMITERS if c not in text)  #610 (line in Coconut source)
                _coconut_match_check_11 = False  #610 (line in Coconut source)
                if TYPE_CHECKING:  #610 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut.unmatched  #610 (line in Coconut source)
                    end = _coconut.unmatched  #610 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0)):  #610 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut.tuple(_coconut.itertools.islice(_coconut_match_to_0, 1))  #610 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_17) >= 1:  #610 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_17[0]  #610 (line in Coconut source)
                        _coconut_match_check_11 = True  #610 (line in Coconut source)
                if _coconut_match_check_11:  #610 (line in Coconut source)
                    end = _coconut_match_set_name_end  #610 (line in Coconut source)
                if _coconut_match_check_11:  #610 (line in Coconut source)
                    return _coconut_tail_call_of(raw)(fr"\verb{end}{text}{end}")  #611 (line in Coconut source)
                half = len(text) // 2  #612 (line in Coconut source)
                return _coconut_tail_call_of(joined)([verb(text[:half]), verb(text[half:])])  #613 (line in Coconut source)







        if _coconut_match_check_12 is False:  #603 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def verb', _coconut_match_args, _coconut_match_kwargs)  #603 (line in Coconut source)




underline = command("underline")  #620 (line in Coconut source)
emph = command("emph")  #621 (line in Coconut source)
textrm = command("textrm")  #622 (line in Coconut source)
textsf = command("textsf")  #623 (line in Coconut source)
texttt = command("texttt")  #624 (line in Coconut source)
textmd = command("textmd")  #625 (line in Coconut source)
textbf = command("textbf")  #626 (line in Coconut source)
textup = command("textup")  #627 (line in Coconut source)
textit = command("textit")  #628 (line in Coconut source)
textsl = command("textsl")  #629 (line in Coconut source)
textsc = command("textsc")  #630 (line in Coconut source)
textnormal = command("textnormal")  #631 (line in Coconut source)


if TYPE_CHECKING:  #634 (line in Coconut source)
    @_coconut.typing.overload  #634 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    def sizecomm(name: str, *ls: Inline) -> LaTeX:  #634 (line in Coconut source)
        """
    sizecomm :: LaTeXC l => String -> l -> l
    -- something in the size that a command sets
    """  #634 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #634 (line in Coconut source)
    @_coconut.typing.overload  #634 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    def sizecomm(name: str, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #634 (line in Coconut source)
        """
    sizecomm :: LaTeXC l => String -> l -> l
    -- something in the size that a command sets
    """  #634 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #634 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    def sizecomm(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #634 (line in Coconut source)
        """
    sizecomm :: LaTeXC l => String -> l -> l
    -- something in the size that a command sets
    """  #634 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #634 (line in Coconut source)
else:  #634 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    @_coconut_match_params('0 name, *ls')  #634 (line in Coconut source)
    def sizecomm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #634 (line in Coconut source)
        """
    sizecomm :: LaTeXC l => String -> l -> l
    -- something in the size that a command sets
    """  #634 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #634 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #634 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #634 (line in Coconut source)
        if not _coconut_match_check_13:  #641 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #641 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #641 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_19  #641 (line in Coconut source)
                if not _coconut_match_kwargs:  #641 (line in Coconut source)
                    _coconut_match_check_13 = True  #641 (line in Coconut source)
            if _coconut_match_check_13:  #641 (line in Coconut source)
                name = _coconut_match_set_name_name  #641 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #641 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(lambda l: TeXBraces(joined([comm0(name), l])), *ls)  #641 (line in Coconut source)



        if _coconut_match_check_13 is False:  #634 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sizecomm', _coconut_match_args, _coconut_match_kwargs)  #634 (line in Coconut source)




def _size(name: str) -> Command:  #644 (line in Coconut source)
    return T.cast(Command, _coconut_partial(sizecomm, name))  #644 (line in Coconut source)


#: tiny, scriptsize, ... :: LaTeXC l => l -> l (and large2 is Large, large3 is LARGE, and huge2 is Huge)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #644 (line in Coconut source)


tiny = _size("tiny")  #648 (line in Coconut source)
scriptsize = _size("scriptsize")  #649 (line in Coconut source)
footnotesize = _size("footnotesize")  #650 (line in Coconut source)
small = _size("small")  #651 (line in Coconut source)
normalsize = _size("normalsize")  #652 (line in Coconut source)
large = _size("large")  #653 (line in Coconut source)
large2 = _size("Large")  #654 (line in Coconut source)
large3 = _size("LARGE")  #655 (line in Coconut source)
huge = _size("huge")  #656 (line in Coconut source)
huge2 = _size("Huge")  #657 (line in Coconut source)


# Tables:


if TYPE_CHECKING:  #663 (line in Coconut source)
    @_coconut.typing.overload  #663 (line in Coconut source)
    @_coconut_tco  #663 (line in Coconut source)
    def tabular(pos: Maybe[Pos], specs: _coconut.typing.Sequence[TableSpec], *ls: Inline) -> LaTeX:  #663 (line in Coconut source)
        """
    tabular :: LaTeXC l => Maybe Pos -> [TableSpec] -> l -> l
    -- a table: its columns, and then its rows, where a & b are two cells (between
    --  parentheses, in an operator's argument), lnbk ends a row, and hline is a line
    """  #663 (line in Coconut source)

        return _environment_with(  #671 (line in Coconut source)
            "tabular", (*_optional(pos), FixArg(TeXRaw(renderAppend(specs)))), ls)  #672 (line in Coconut source)


    @_coconut.typing.overload  #663 (line in Coconut source)
    @_coconut_tco  #663 (line in Coconut source)
    def tabular(pos: Maybe[Pos], specs: _coconut.typing.Sequence[TableSpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #663 (line in Coconut source)
        """
    tabular :: LaTeXC l => Maybe Pos -> [TableSpec] -> l -> l
    -- a table: its columns, and then its rows, where a & b are two cells (between
    --  parentheses, in an operator's argument), lnbk ends a row, and hline is a line
    """  #663 (line in Coconut source)

        return _environment_with(  #671 (line in Coconut source)
            "tabular", (*_optional(pos), FixArg(TeXRaw(renderAppend(specs)))), ls)  #672 (line in Coconut source)


    @_coconut_tco  #663 (line in Coconut source)
    def tabular(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #663 (line in Coconut source)
        """
    tabular :: LaTeXC l => Maybe Pos -> [TableSpec] -> l -> l
    -- a table: its columns, and then its rows, where a & b are two cells (between
    --  parentheses, in an operator's argument), lnbk ends a row, and hline is a line
    """  #663 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #663 (line in Coconut source)
else:  #663 (line in Coconut source)
    @_coconut_tco  #663 (line in Coconut source)
    @_coconut_match_params('0 pos, specs, *ls')  #663 (line in Coconut source)
    def tabular(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #663 (line in Coconut source)
        """
    tabular :: LaTeXC l => Maybe Pos -> [TableSpec] -> l -> l
    -- a table: its columns, and then its rows, where a & b are two cells (between
    --  parentheses, in an operator's argument), lnbk ends a row, and hline is a line
    """  #663 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #663 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #663 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #663 (line in Coconut source)
        if not _coconut_match_check_14:  #671 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("specs" in _coconut_match_kwargs)):  #671 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #671 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pos")  #671 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("specs")  #671 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_20  #671 (line in Coconut source)
                _coconut_match_set_name_specs = _coconut_match_temp_21  #671 (line in Coconut source)
                if not _coconut_match_kwargs:  #671 (line in Coconut source)
                    _coconut_match_check_14 = True  #671 (line in Coconut source)
            if _coconut_match_check_14:  #671 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #671 (line in Coconut source)
                specs = _coconut_match_set_name_specs  #671 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #671 (line in Coconut source)

                return _coconut_tail_call_of(_environment_with)(  #671 (line in Coconut source)
                    "tabular", (*_optional(pos), FixArg(TeXRaw(renderAppend(specs)))), ls)  #672 (line in Coconut source)



        if _coconut_match_check_14 is False:  #663 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tabular', _coconut_match_args, _coconut_match_kwargs)  #663 (line in Coconut source)




if TYPE_CHECKING:  #676 (line in Coconut source)
    @_coconut.typing.overload  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def array(pos: Maybe[Pos], specs: _coconut.typing.Sequence[TableSpec], *ls: Inline) -> LaTeX:  #676 (line in Coconut source)
        """
    array :: LaTeXC l => Maybe Pos -> [TableSpec] -> l -> l
    -- a table in math
    """  #676 (line in Coconut source)

        return _environment_with(  #683 (line in Coconut source)
            "array", (*_optional(pos), FixArg(TeXRaw(renderAppend(specs)))), ls)  #684 (line in Coconut source)


    #: hline, tabularnewline, arraybackslash :: LaTeXC l => l
    @_coconut.typing.overload  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def array(pos: Maybe[Pos], specs: _coconut.typing.Sequence[TableSpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #676 (line in Coconut source)
        """
    array :: LaTeXC l => Maybe Pos -> [TableSpec] -> l -> l
    -- a table in math
    """  #676 (line in Coconut source)

        return _environment_with(  #683 (line in Coconut source)
            "array", (*_optional(pos), FixArg(TeXRaw(renderAppend(specs)))), ls)  #684 (line in Coconut source)



    @_coconut_tco  #676 (line in Coconut source)
    def array(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #676 (line in Coconut source)
        """
    array :: LaTeXC l => Maybe Pos -> [TableSpec] -> l -> l
    -- a table in math
    """  #676 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #676 (line in Coconut source)
else:  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    @_coconut_match_params('0 pos, specs, *ls')  #676 (line in Coconut source)
    def array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #676 (line in Coconut source)
        """
    array :: LaTeXC l => Maybe Pos -> [TableSpec] -> l -> l
    -- a table in math
    """  #676 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #676 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #676 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #676 (line in Coconut source)
        if not _coconut_match_check_15:  #683 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("specs" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #683 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pos")  #683 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("specs")  #683 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_22  #683 (line in Coconut source)
                _coconut_match_set_name_specs = _coconut_match_temp_23  #683 (line in Coconut source)
                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                    _coconut_match_check_15 = True  #683 (line in Coconut source)
            if _coconut_match_check_15:  #683 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #683 (line in Coconut source)
                specs = _coconut_match_set_name_specs  #683 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #683 (line in Coconut source)

                return _coconut_tail_call_of(_environment_with)(  #683 (line in Coconut source)
                    "array", (*_optional(pos), FixArg(TeXRaw(renderAppend(specs)))), ls)  #684 (line in Coconut source)




        if _coconut_match_check_15 is False:  #676 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def array', _coconut_match_args, _coconut_match_kwargs)  #676 (line in Coconut source)




hline = commS("hline ")  #689 (line in Coconut source)
tabularnewline = commS("tabularnewline ")  #690 (line in Coconut source)
arraybackslash = commS("arraybackslash ")  #691 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def tabularnewlineSpc(space: Measure) -> LaTeX:  #694 (line in Coconut source)
    """
    tabularnewlineSpc :: LaTeXC l => Measure -> l
    """  #697 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("tabularnewline", tuple(_option(space)))  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabularnewlineSpc)  #694 (line in Coconut source)


if TYPE_CHECKING:  #701 (line in Coconut source)
    @_coconut.typing.overload  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    def multicolumn(n: int, specs: _coconut.typing.Sequence[TableSpec], *ls: Inline) -> LaTeX:  #701 (line in Coconut source)
        """
    multicolumn :: LaTeXC l => Int -> [TableSpec] -> l -> l
    -- a cell that takes n columns
    """  #701 (line in Coconut source)

        return _command_with(  #708 (line in Coconut source)
            "multicolumn", (_fixed(n), FixArg(TeXRaw(renderAppend(specs)))), ls)  #709 (line in Coconut source)


    @_coconut.typing.overload  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    def multicolumn(n: int, specs: _coconut.typing.Sequence[TableSpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #701 (line in Coconut source)
        """
    multicolumn :: LaTeXC l => Int -> [TableSpec] -> l -> l
    -- a cell that takes n columns
    """  #701 (line in Coconut source)

        return _command_with(  #708 (line in Coconut source)
            "multicolumn", (_fixed(n), FixArg(TeXRaw(renderAppend(specs)))), ls)  #709 (line in Coconut source)


    @_coconut_tco  #701 (line in Coconut source)
    def multicolumn(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #701 (line in Coconut source)
        """
    multicolumn :: LaTeXC l => Int -> [TableSpec] -> l -> l
    -- a cell that takes n columns
    """  #701 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #701 (line in Coconut source)
else:  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    @_coconut_match_params('0 n, specs, *ls')  #701 (line in Coconut source)
    def multicolumn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #701 (line in Coconut source)
        """
    multicolumn :: LaTeXC l => Int -> [TableSpec] -> l -> l
    -- a cell that takes n columns
    """  #701 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #701 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #701 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #701 (line in Coconut source)
        if not _coconut_match_check_16:  #708 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("specs" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #708 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #708 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("specs")  #708 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_24  #708 (line in Coconut source)
                _coconut_match_set_name_specs = _coconut_match_temp_25  #708 (line in Coconut source)
                if not _coconut_match_kwargs:  #708 (line in Coconut source)
                    _coconut_match_check_16 = True  #708 (line in Coconut source)
            if _coconut_match_check_16:  #708 (line in Coconut source)
                n = _coconut_match_set_name_n  #708 (line in Coconut source)
                specs = _coconut_match_set_name_specs  #708 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #708 (line in Coconut source)

                return _coconut_tail_call_of(_command_with)(  #708 (line in Coconut source)
                    "multicolumn", (_fixed(n), FixArg(TeXRaw(renderAppend(specs)))), ls)  #709 (line in Coconut source)



        if _coconut_match_check_16 is False:  #701 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def multicolumn', _coconut_match_args, _coconut_match_kwargs)  #701 (line in Coconut source)




def cells(ls: _coconut.typing.Iterable[LaTeX]) -> LaTeX:  #713 (line in Coconut source)
    """Cells, with & between them."""  #714 (line in Coconut source)
    return reduce((_coconut.operator.and_), ls)  # type: ignore  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cells)  #713 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def matrixTabular(titles: _coconut.typing.Iterable[Inline], rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> LaTeX:  #718 (line in Coconut source)
    """
    matrixTabular :: (LaTeXC l, Texy a) => [l] -> Matrix a -> l
    -- a table of a Matrix (of prelude.Numeric.LinearAlgebra) or any other rows,
    --  below the titles of its columns, with lines between everything
    """  #723 (line in Coconut source)
    _coconut_where_names_0 = tuple(map(toLaTeXC, titles))  #733 (line in Coconut source)


    return _coconut_tail_call_of(tabular)(  #724 (line in Coconut source)
        nothing,  #725 (line in Coconut source)
        [VerticalLine(), *((CenterColumn(), VerticalLine()) * len(_coconut_where_names_0))],  #726 (line in Coconut source)
        hline,  #727 (line in Coconut source)
        cells(_coconut_where_names_0),  #728 (line in Coconut source)
        lnbk,  #729 (line in Coconut source)
        hline,  #730 (line in Coconut source)
        *(l for row in rows for l in (cells(map(texy, row)), lnbk, hline)))  #731 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrixTabular)  #718 (line in Coconut source)


@_coconut_tco  #736 (line in Coconut source)
def cline(i: int, j: int) -> LaTeX:  #736 (line in Coconut source)
    """
    cline :: LaTeXC l => Int -> Int -> l
    -- a line below the columns from i to j
    """  #740 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("cline", (FixArg(TeXRaw(f"{i}-{j}")),))  #741 (line in Coconut source)


# Boxes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cline)  #736 (line in Coconut source)


if TYPE_CHECKING:  #747 (line in Coconut source)
    @_coconut.typing.overload  #747 (line in Coconut source)
    @_coconut_tco  #747 (line in Coconut source)
    def parbox(pos: Maybe[Pos], width: Measure, *ls: Inline) -> LaTeX:  #747 (line in Coconut source)
        """
    parbox :: LaTeXC l => Maybe Pos -> Measure -> l -> l
    """  #747 (line in Coconut source)

        return _command_with("parbox", (*_optional(pos), _fixed(width)), ls)  #753 (line in Coconut source)


    @_coconut.typing.overload  #747 (line in Coconut source)
    @_coconut_tco  #747 (line in Coconut source)
    def parbox(pos: Maybe[Pos], width: Measure, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #747 (line in Coconut source)
        """
    parbox :: LaTeXC l => Maybe Pos -> Measure -> l -> l
    """  #747 (line in Coconut source)

        return _command_with("parbox", (*_optional(pos), _fixed(width)), ls)  #753 (line in Coconut source)


    @_coconut_tco  #747 (line in Coconut source)
    def parbox(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #747 (line in Coconut source)
        """
    parbox :: LaTeXC l => Maybe Pos -> Measure -> l -> l
    """  #747 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #747 (line in Coconut source)
else:  #747 (line in Coconut source)
    @_coconut_tco  #747 (line in Coconut source)
    @_coconut_match_params('0 pos, width, *ls')  #747 (line in Coconut source)
    def parbox(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #747 (line in Coconut source)
        """
    parbox :: LaTeXC l => Maybe Pos -> Measure -> l -> l
    """  #747 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #747 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #747 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #747 (line in Coconut source)
        if not _coconut_match_check_17:  #753 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)):  #753 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #753 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pos")  #753 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #753 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_26  #753 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_27  #753 (line in Coconut source)
                if not _coconut_match_kwargs:  #753 (line in Coconut source)
                    _coconut_match_check_17 = True  #753 (line in Coconut source)
            if _coconut_match_check_17:  #753 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #753 (line in Coconut source)
                width = _coconut_match_set_name_width  #753 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #753 (line in Coconut source)

                return _coconut_tail_call_of(_command_with)("parbox", (*_optional(pos), _fixed(width)), ls)  #753 (line in Coconut source)



        if _coconut_match_check_17 is False:  #747 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parbox', _coconut_match_args, _coconut_match_kwargs)  #747 (line in Coconut source)




if TYPE_CHECKING:  #756 (line in Coconut source)
    @_coconut.typing.overload  #756 (line in Coconut source)
    @_coconut_tco  #756 (line in Coconut source)
    def makebox(width: Maybe[Measure], pos: Maybe[HPos], *ls: Inline) -> LaTeX:  #756 (line in Coconut source)
        """
    makebox :: LaTeXC l => Maybe Measure -> Maybe HPos -> l -> l
    """  #756 (line in Coconut source)

        return _command_with(  #762 (line in Coconut source)
            "makebox", (*_optional(width), *_optional(pos)), ls)  #763 (line in Coconut source)


    @_coconut.typing.overload  #756 (line in Coconut source)
    @_coconut_tco  #756 (line in Coconut source)
    def makebox(width: Maybe[Measure], pos: Maybe[HPos], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #756 (line in Coconut source)
        """
    makebox :: LaTeXC l => Maybe Measure -> Maybe HPos -> l -> l
    """  #756 (line in Coconut source)

        return _command_with(  #762 (line in Coconut source)
            "makebox", (*_optional(width), *_optional(pos)), ls)  #763 (line in Coconut source)


    @_coconut_tco  #756 (line in Coconut source)
    def makebox(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #756 (line in Coconut source)
        """
    makebox :: LaTeXC l => Maybe Measure -> Maybe HPos -> l -> l
    """  #756 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #756 (line in Coconut source)
else:  #756 (line in Coconut source)
    @_coconut_tco  #756 (line in Coconut source)
    @_coconut_match_params('0 width, pos, *ls')  #756 (line in Coconut source)
    def makebox(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #756 (line in Coconut source)
        """
    makebox :: LaTeXC l => Maybe Measure -> Maybe HPos -> l -> l
    """  #756 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #756 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #756 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #756 (line in Coconut source)
        if not _coconut_match_check_18:  #762 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)):  #762 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #762 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("width")  #762 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #762 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_28  #762 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_29  #762 (line in Coconut source)
                if not _coconut_match_kwargs:  #762 (line in Coconut source)
                    _coconut_match_check_18 = True  #762 (line in Coconut source)
            if _coconut_match_check_18:  #762 (line in Coconut source)
                width = _coconut_match_set_name_width  #762 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #762 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #762 (line in Coconut source)

                return _coconut_tail_call_of(_command_with)(  #762 (line in Coconut source)
                    "makebox", (*_optional(width), *_optional(pos)), ls)  #763 (line in Coconut source)



        if _coconut_match_check_18 is False:  #756 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makebox', _coconut_match_args, _coconut_match_kwargs)  #756 (line in Coconut source)




if TYPE_CHECKING:  #767 (line in Coconut source)
    @_coconut.typing.overload  #767 (line in Coconut source)
    @_coconut_tco  #767 (line in Coconut source)
    def framebox(width: Maybe[Measure], pos: Maybe[HPos], *ls: Inline) -> LaTeX:  #767 (line in Coconut source)
        """
    framebox :: LaTeXC l => Maybe Measure -> Maybe HPos -> l -> l
    """  #767 (line in Coconut source)

        return _command_with(  #773 (line in Coconut source)
            "framebox", (*_optional(width), *_optional(pos)), ls)  #774 (line in Coconut source)


    @_coconut.typing.overload  #767 (line in Coconut source)
    @_coconut_tco  #767 (line in Coconut source)
    def framebox(width: Maybe[Measure], pos: Maybe[HPos], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #767 (line in Coconut source)
        """
    framebox :: LaTeXC l => Maybe Measure -> Maybe HPos -> l -> l
    """  #767 (line in Coconut source)

        return _command_with(  #773 (line in Coconut source)
            "framebox", (*_optional(width), *_optional(pos)), ls)  #774 (line in Coconut source)


    @_coconut_tco  #767 (line in Coconut source)
    def framebox(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #767 (line in Coconut source)
        """
    framebox :: LaTeXC l => Maybe Measure -> Maybe HPos -> l -> l
    """  #767 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #767 (line in Coconut source)
else:  #767 (line in Coconut source)
    @_coconut_tco  #767 (line in Coconut source)
    @_coconut_match_params('0 width, pos, *ls')  #767 (line in Coconut source)
    def framebox(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #767 (line in Coconut source)
        """
    framebox :: LaTeXC l => Maybe Measure -> Maybe HPos -> l -> l
    """  #767 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #767 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #767 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #767 (line in Coconut source)
        if not _coconut_match_check_19:  #773 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)):  #773 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #773 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("width")  #773 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #773 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_30  #773 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_31  #773 (line in Coconut source)
                if not _coconut_match_kwargs:  #773 (line in Coconut source)
                    _coconut_match_check_19 = True  #773 (line in Coconut source)
            if _coconut_match_check_19:  #773 (line in Coconut source)
                width = _coconut_match_set_name_width  #773 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #773 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #773 (line in Coconut source)

                return _coconut_tail_call_of(_command_with)(  #773 (line in Coconut source)
                    "framebox", (*_optional(width), *_optional(pos)), ls)  #774 (line in Coconut source)



        if _coconut_match_check_19 is False:  #767 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def framebox', _coconut_match_args, _coconut_match_kwargs)  #767 (line in Coconut source)




if TYPE_CHECKING:  #778 (line in Coconut source)
    @_coconut.typing.overload  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    def raisebox(much: Measure, height: Maybe[Measure], depth: Maybe[Measure], *ls: Inline) -> LaTeX:  #778 (line in Coconut source)
        """
    raisebox :: LaTeXC l => Measure -> Maybe Measure -> Maybe Measure -> l -> l
    -- raises something, and says how much it goes above and below the line
    """  #778 (line in Coconut source)

        return _command_with(  #795 (line in Coconut source)
            "raisebox", (_fixed(much), *_optional(height), *_optional(depth)), ls)  #796 (line in Coconut source)


    @_coconut.typing.overload  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    def raisebox(much: Measure, height: Maybe[Measure], depth: Maybe[Measure], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #778 (line in Coconut source)
        """
    raisebox :: LaTeXC l => Measure -> Maybe Measure -> Maybe Measure -> l -> l
    -- raises something, and says how much it goes above and below the line
    """  #778 (line in Coconut source)

        return _command_with(  #795 (line in Coconut source)
            "raisebox", (_fixed(much), *_optional(height), *_optional(depth)), ls)  #796 (line in Coconut source)


    @_coconut_tco  #778 (line in Coconut source)
    def raisebox(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #778 (line in Coconut source)
        """
    raisebox :: LaTeXC l => Measure -> Maybe Measure -> Maybe Measure -> l -> l
    -- raises something, and says how much it goes above and below the line
    """  #778 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #778 (line in Coconut source)
else:  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    @_coconut_match_params('0 much, height, depth, *ls')  #778 (line in Coconut source)
    def raisebox(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #778 (line in Coconut source)
        """
    raisebox :: LaTeXC l => Measure -> Maybe Measure -> Maybe Measure -> l -> l
    -- raises something, and says how much it goes above and below the line
    """  #778 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #778 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #778 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #778 (line in Coconut source)
        if not _coconut_match_check_20:  #795 (line in Coconut source)
            if _coconut_match_args_len >= 3 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("much" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("depth" in _coconut_match_kwargs)):  #795 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[3:]  #795 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("much")  #795 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("height")  #795 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("depth")  #795 (line in Coconut source)
                _coconut_match_set_name_much = _coconut_match_temp_32  #795 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_temp_33  #795 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_temp_34  #795 (line in Coconut source)
                if not _coconut_match_kwargs:  #795 (line in Coconut source)
                    _coconut_match_check_20 = True  #795 (line in Coconut source)
            if _coconut_match_check_20:  #795 (line in Coconut source)
                much = _coconut_match_set_name_much  #795 (line in Coconut source)
                height = _coconut_match_set_name_height  #795 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #795 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #795 (line in Coconut source)

                return _coconut_tail_call_of(_command_with)(  #795 (line in Coconut source)
                    "raisebox", (_fixed(much), *_optional(height), *_optional(depth)), ls)  #796 (line in Coconut source)



        if _coconut_match_check_20 is False:  #778 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def raisebox', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)




@_coconut_tco  #800 (line in Coconut source)
def rule(lift_: Maybe[Measure], width: Measure, height: Measure) -> LaTeX:  #800 (line in Coconut source)
    """
    rule :: LaTeXC l => Maybe Measure -> Measure -> Measure -> l
    -- a black rectangle, which can be lifted
    """  #804 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("rule", (*_optional(lift_), _fixed(width), _fixed(height)))  #805 (line in Coconut source)


# References and files:


#: caption, cite :: LaTeXC l => l -> l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rule)  #800 (line in Coconut source)


caption = command("caption")  #812 (line in Coconut source)
cite = command("cite")  #813 (line in Coconut source)


if TYPE_CHECKING:  #816 (line in Coconut source)
    @_coconut_tco  #816 (line in Coconut source)
    def _named(name: str, l: Inside) -> T.Any:  #816 (line in Coconut source)
        """A command with a name inside, which is always text."""  #816 (line in Coconut source)

        return liftL(lambda l: TeXComm(name, (_fixed(l),)), l)  #819 (line in Coconut source)


#: label, ref, pageref :: LaTeXC l => l -> l
else:  #816 (line in Coconut source)
    @_coconut_tco  #816 (line in Coconut source)
    @_coconut_match_params('0 name, l', {"name": 'str', "l": 'Inside', "return": 'T.Any'})  #816 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #816 (line in Coconut source)
        """A command with a name inside, which is always text."""  #816 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #816 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #816 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #816 (line in Coconut source)
        if not _coconut_match_check_21:  #819 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("l" in _coconut_match_kwargs)):  #819 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #819 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("l")  #819 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_35  #819 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_36  #819 (line in Coconut source)
                if not _coconut_match_kwargs:  #819 (line in Coconut source)
                    _coconut_match_check_21 = True  #819 (line in Coconut source)
            if _coconut_match_check_21:  #819 (line in Coconut source)
                name = _coconut_match_set_name_name  #819 (line in Coconut source)
                l = _coconut_match_set_name_l  #819 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(lambda l: TeXComm(name, (_fixed(l),)), l)  #819 (line in Coconut source)




        if _coconut_match_check_21 is False:  #816 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs)  #816 (line in Coconut source)




label: Command = T.cast(Command, _coconut_partial(_named, "label"))  #823 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #823 (line in Coconut source)
ref: Command = T.cast(Command, _coconut_partial(_named, "ref"))  #824 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #824 (line in Coconut source)
pageref: Command = T.cast(Command, _coconut_partial(_named, "pageref"))  #825 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #825 (line in Coconut source)


@_coconut_tco  #828 (line in Coconut source)
def input(path: str) -> LaTeX:  #828 (line in Coconut source)
    """
    input :: LaTeXC l => FilePath -> l
    """  #831 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("input", (FixArg(TeXRaw(path)),))  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(input)  #828 (line in Coconut source)


@_coconut_tco  #835 (line in Coconut source)
def include(path: str) -> LaTeX:  #835 (line in Coconut source)
    """
    include :: LaTeXC l => FilePath -> l
    """  #838 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("include", (FixArg(TeXRaw(path)),))  #839 (line in Coconut source)


# This package's own name:


#: hatex, hatex3 :: LaTeXC l => l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(include)  #835 (line in Coconut source)


hatex: LaTeX = mbox("H", hspace(Ex(-0.3)), textsc("a"), hspace(Ex(-0.3)), tex)  #846 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #846 (line in Coconut source)
hatex3: LaTeX = joined([hatex, emph(textbf("3"))])  #847 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #847 (line in Coconut source)


__all__ = [  #850 (line in Coconut source)
    "A0",  #851 (line in Coconut source)
    "a0paper",  #852 (line in Coconut source)
    "A1",  #853 (line in Coconut source)
    "a1paper",  #854 (line in Coconut source)
    "A2",  #855 (line in Coconut source)
    "a2paper",  #856 (line in Coconut source)
    "A3",  #857 (line in Coconut source)
    "a3paper",  #858 (line in Coconut source)
    "A4",  #859 (line in Coconut source)
    "a4paper",  #860 (line in Coconut source)
    "A5",  #861 (line in Coconut source)
    "a5paper",  #862 (line in Coconut source)
    "A6",  #863 (line in Coconut source)
    "a6paper",  #864 (line in Coconut source)
    "abstract",  #865 (line in Coconut source)
    "addtocounter",  #866 (line in Coconut source)
    "addvspace",  #867 (line in Coconut source)
    "alph",  #868 (line in Coconut source)
    "alph_",  #869 (line in Coconut source)
    "appendix",  #870 (line in Coconut source)
    "arabic",  #871 (line in Coconut source)
    "array",  #872 (line in Coconut source)
    "arraybackslash",  #873 (line in Coconut source)
    "article",  #874 (line in Coconut source)
    "author",  #875 (line in Coconut source)
    "B0",  #876 (line in Coconut source)
    "b0paper",  #877 (line in Coconut source)
    "B1",  #878 (line in Coconut source)
    "b1paper",  #879 (line in Coconut source)
    "B2",  #880 (line in Coconut source)
    "b2paper",  #881 (line in Coconut source)
    "B3",  #882 (line in Coconut source)
    "b3paper",  #883 (line in Coconut source)
    "B4",  #884 (line in Coconut source)
    "b4paper",  #885 (line in Coconut source)
    "B5",  #886 (line in Coconut source)
    "b5paper",  #887 (line in Coconut source)
    "B6",  #888 (line in Coconut source)
    "b6paper",  #889 (line in Coconut source)
    "baselineskip",  #890 (line in Coconut source)
    "between",  #891 (line in Coconut source)
    "bigskip",  #892 (line in Coconut source)
    "book",  #893 (line in Coconut source)
    "caption",  #894 (line in Coconut source)
    "cells",  #895 (line in Coconut source)
    "center",  #896 (line in Coconut source)
    "centering",  #897 (line in Coconut source)
    "chapter",  #898 (line in Coconut source)
    "cite",  #899 (line in Coconut source)
    "ClassOption",  #900 (line in Coconut source)
    "cleardoublepage",  #901 (line in Coconut source)
    "clearpage",  #902 (line in Coconut source)
    "cline",  #903 (line in Coconut source)
    "comment",  #904 (line in Coconut source)
    "commented",  #905 (line in Coconut source)
    "customopt",  #906 (line in Coconut source)
    "CustomOption",  #907 (line in Coconut source)
    "date",  #908 (line in Coconut source)
    "ddots",  #909 (line in Coconut source)
    "description",  #910 (line in Coconut source)
    "document",  #911 (line in Coconut source)
    "documentclass",  #912 (line in Coconut source)
    "dotfill",  #913 (line in Coconut source)
    "draft",  #914 (line in Coconut source)
    "Draft",  #915 (line in Coconut source)
    "emph",  #916 (line in Coconut source)
    "empty",  #917 (line in Coconut source)
    "enumerate",  #918 (line in Coconut source)
    "Executive",  #919 (line in Coconut source)
    "executivepaper",  #920 (line in Coconut source)
    "fbox",  #921 (line in Coconut source)
    "figure",  #922 (line in Coconut source)
    "Fleqn",  #923 (line in Coconut source)
    "fleqn",  #924 (line in Coconut source)
    "flushleft",  #925 (line in Coconut source)
    "flushright",  #926 (line in Coconut source)
    "FontSize",  #927 (line in Coconut source)
    "footnote",  #928 (line in Coconut source)
    "footnotemark",  #929 (line in Coconut source)
    "footnotesize",  #930 (line in Coconut source)
    "footnotetext",  #931 (line in Coconut source)
    "framebox",  #932 (line in Coconut source)
    "hatex",  #933 (line in Coconut source)
    "hatex3",  #934 (line in Coconut source)
    "headings",  #935 (line in Coconut source)
    "hfill",  #936 (line in Coconut source)
    "hline",  #937 (line in Coconut source)
    "hrulefill",  #938 (line in Coconut source)
    "hspace",  #939 (line in Coconut source)
    "hspace_",  #940 (line in Coconut source)
    "huge",  #941 (line in Coconut source)
    "huge2",  #942 (line in Coconut source)
    "hyp",  #943 (line in Coconut source)
    "hyphenation",  #944 (line in Coconut source)
    "include",  #945 (line in Coconut source)
    "indent",  #946 (line in Coconut source)
    "input",  #947 (line in Coconut source)
    "institute",  #948 (line in Coconut source)
    "item",  #949 (line in Coconut source)
    "itemize",  #950 (line in Coconut source)
    "label",  #951 (line in Coconut source)
    "Landscape",  #952 (line in Coconut source)
    "landscape",  #953 (line in Coconut source)
    "large",  #954 (line in Coconut source)
    "large2",  #955 (line in Coconut source)
    "large3",  #956 (line in Coconut source)
    "latex",  #957 (line in Coconut source)
    "laTeX2",  #958 (line in Coconut source)
    "laTeXe",  #959 (line in Coconut source)
    "ldots",  #960 (line in Coconut source)
    "Legal",  #961 (line in Coconut source)
    "legalpaper",  #962 (line in Coconut source)
    "leqno",  #963 (line in Coconut source)
    "Leqno",  #964 (line in Coconut source)
    "Letter",  #965 (line in Coconut source)
    "letterpaper",  #966 (line in Coconut source)
    "linebreak",  #967 (line in Coconut source)
    "linespread",  #968 (line in Coconut source)
    "linewidth",  #969 (line in Coconut source)
    "lnbk",  #970 (line in Coconut source)
    "lnbk_",  #971 (line in Coconut source)
    "lnbkspc",  #972 (line in Coconut source)
    "lnbkspc_",  #973 (line in Coconut source)
    "makebox",  #974 (line in Coconut source)
    "maketitle",  #975 (line in Coconut source)
    "markboth",  #976 (line in Coconut source)
    "markright",  #977 (line in Coconut source)
    "matrixTabular",  #978 (line in Coconut source)
    "mbox",  #979 (line in Coconut source)
    "medskip",  #980 (line in Coconut source)
    "minimal",  #981 (line in Coconut source)
    "minipage",  #982 (line in Coconut source)
    "multicolumn",  #983 (line in Coconut source)
    "myheadings",  #984 (line in Coconut source)
    "newline",  #985 (line in Coconut source)
    "newpage",  #986 (line in Coconut source)
    "noindent",  #987 (line in Coconut source)
    "nolinebreak",  #988 (line in Coconut source)
    "nopagebreak",  #989 (line in Coconut source)
    "normalsize",  #990 (line in Coconut source)
    "notitlepage",  #991 (line in Coconut source)
    "NoTitlePage",  #992 (line in Coconut source)
    "onecolumn",  #993 (line in Coconut source)
    "OneColumn",  #994 (line in Coconut source)
    "oneside",  #995 (line in Coconut source)
    "OneSide",  #996 (line in Coconut source)
    "OpenAny",  #997 (line in Coconut source)
    "openany",  #998 (line in Coconut source)
    "openright",  #999 (line in Coconut source)
    "OpenRight",  #1000 (line in Coconut source)
    "pagebreak",  #1001 (line in Coconut source)
    "pagenumbering",  #1002 (line in Coconut source)
    "pageref",  #1003 (line in Coconut source)
    "pagestyle",  #1004 (line in Coconut source)
    "Paper",  #1005 (line in Coconut source)
    "PaperType",  #1006 (line in Coconut source)
    "par",  #1007 (line in Coconut source)
    "paragraph",  #1008 (line in Coconut source)
    "parbox",  #1009 (line in Coconut source)
    "part",  #1010 (line in Coconut source)
    "plain",  #1011 (line in Coconut source)
    "proc",  #1012 (line in Coconut source)
    "protect",  #1013 (line in Coconut source)
    "qquad",  #1014 (line in Coconut source)
    "qts",  #1015 (line in Coconut source)
    "quad",  #1016 (line in Coconut source)
    "quote",  #1017 (line in Coconut source)
    "raggedleft",  #1018 (line in Coconut source)
    "raggedright",  #1019 (line in Coconut source)
    "raisebox",  #1020 (line in Coconut source)
    "raw",  #1021 (line in Coconut source)
    "ref",  #1022 (line in Coconut source)
    "report",  #1023 (line in Coconut source)
    "roman",  #1024 (line in Coconut source)
    "roman_",  #1025 (line in Coconut source)
    "rule",  #1026 (line in Coconut source)
    "scriptsize",  #1027 (line in Coconut source)
    "section",  #1028 (line in Coconut source)
    "section_",  #1029 (line in Coconut source)
    "sizecomm",  #1030 (line in Coconut source)
    "slides",  #1031 (line in Coconut source)
    "small",  #1032 (line in Coconut source)
    "smallskip",  #1033 (line in Coconut source)
    "stepcounter",  #1034 (line in Coconut source)
    "stretch",  #1035 (line in Coconut source)
    "subparagraph",  #1036 (line in Coconut source)
    "subsection",  #1037 (line in Coconut source)
    "subsection_",  #1038 (line in Coconut source)
    "subsubsection",  #1039 (line in Coconut source)
    "subsubsection_",  #1040 (line in Coconut source)
    "table",  #1041 (line in Coconut source)
    "tableofcontents",  #1042 (line in Coconut source)
    "tabular",  #1043 (line in Coconut source)
    "tabularnewline",  #1044 (line in Coconut source)
    "tabularnewlineSpc",  #1045 (line in Coconut source)
    "tex",  #1046 (line in Coconut source)
    "textbf",  #1047 (line in Coconut source)
    "textheight",  #1048 (line in Coconut source)
    "textit",  #1049 (line in Coconut source)
    "textmd",  #1050 (line in Coconut source)
    "textnormal",  #1051 (line in Coconut source)
    "textrm",  #1052 (line in Coconut source)
    "textsc",  #1053 (line in Coconut source)
    "textsf",  #1054 (line in Coconut source)
    "textsl",  #1055 (line in Coconut source)
    "texttt",  #1056 (line in Coconut source)
    "textup",  #1057 (line in Coconut source)
    "textwidth",  #1058 (line in Coconut source)
    "thanks",  #1059 (line in Coconut source)
    "thePage",  #1060 (line in Coconut source)
    "thispagestyle",  #1061 (line in Coconut source)
    "tiny",  #1062 (line in Coconut source)
    "title",  #1063 (line in Coconut source)
    "titlepage",  #1064 (line in Coconut source)
    "TitlePage",  #1065 (line in Coconut source)
    "today",  #1066 (line in Coconut source)
    "twocolumn",  #1067 (line in Coconut source)
    "TwoColumn",  #1068 (line in Coconut source)
    "twoside",  #1069 (line in Coconut source)
    "TwoSide",  #1070 (line in Coconut source)
    "underline",  #1071 (line in Coconut source)
    "usepackage",  #1072 (line in Coconut source)
    "vdots",  #1073 (line in Coconut source)
    "verb",  #1074 (line in Coconut source)
    "verbatim",  #1075 (line in Coconut source)
    "verse",  #1076 (line in Coconut source)
    "vfill",  #1077 (line in Coconut source)
    "vspace",  #1078 (line in Coconut source)
    "vspace_"]  #1079 (line in Coconut source)
