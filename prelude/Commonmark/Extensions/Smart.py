#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfec507bd

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/Smart.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.Smart: curly quotes, dashes ("--" and "---"), and
ellipses ("...").
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.instances import instance  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.base.instances import overloaded  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Commonmark.Html import Html  #12 (line in Coconut source)
from prelude.Commonmark.Html import htmlText  #12 (line in Coconut source)
from prelude.Commonmark.Inlines import FormattingSpec  #13 (line in Coconut source)
from prelude.Commonmark.Inlines import InlineParser  #13 (line in Coconut source)
from prelude.Commonmark.Inlines import getOutput  #13 (line in Coconut source)
from prelude.Commonmark.Inlines import startsWith  #13 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #14 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #15 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #16 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #16 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbols  #16 (line in Coconut source)
from prelude.Commonmark.Types import str_  #17 (line in Coconut source)
from prelude.Text.Parsec import lazy  #18 (line in Coconut source)
from prelude.Text.Parsec import count  #18 (line in Coconut source)
from prelude.Text.Parsec import try_  #18 (line in Coconut source)


@overloaded  #21 (line in Coconut source)
@_coconut_tco  #22 (line in Coconut source)
def singleQuoted(x: T.Any) -> T.Any:  #22 (line in Coconut source)
    """
    singleQuoted :: HasQuoted il => il -> il
    -- a type implements this with __singleQuoted__
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasQuoted", x)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleQuoted)  #21 (line in Coconut source)


@overloaded  #30 (line in Coconut source)
@_coconut_tco  #31 (line in Coconut source)
def doubleQuoted(x: T.Any) -> T.Any:  #31 (line in Coconut source)
    """
    doubleQuoted :: HasQuoted il => il -> il
    -- a type implements this with __doubleQuoted__
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasQuoted", x)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleQuoted)  #30 (line in Coconut source)


@instance(Html)  #39 (line in Coconut source)
class _HtmlQuoted():  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __singleQuoted__(self: T.Any) -> Html:  #41 (line in Coconut source)
        return _coconut_tail_call_of(_between)("‘", self, "’")  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __doubleQuoted__(self: T.Any) -> Html:  #43 (line in Coconut source)
        return _coconut_tail_call_of(_between)("“", self, "”")  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def _between(opening: str, x: Html, closing: str) -> Html:  #46 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(mappend(htmlText(opening), x), htmlText(closing))  #46 (line in Coconut source)


#: pEllipses :: (Monad m, IsInline a) => InlineParser m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #46 (line in Coconut source)


pEllipses: InlineParser[T.Any] = try_(count(3, symbol(".")).__bind__(lambda _: getOutput.__fmap__(_coconut_complex_partial(str_, {1: "…"}, 2, ()))))  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    def _dashes(n: int) -> (_coconut.typing.Tuple[int, int]):  #53 (line in Coconut source)
        """How many em and en dashes this many hyphens are."""  #53 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": '(_coconut.typing.Tuple[int, int])'})  #53 (line in Coconut source)
    def _dashes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """How many em and en dashes this many hyphens are."""  #53 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #53 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #56 (line in Coconut source)
                n = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #56 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                n = _coconut_match_set_name_n  #56 (line in Coconut source)
                if n % 3 == 0:  #56 (line in Coconut source)

                    return (n // 3, 0)  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_0 = False  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #57 (line in Coconut source)
                n = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #57 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                n = _coconut_match_set_name_n  #57 (line in Coconut source)
                if n % 2 == 0:  #57 (line in Coconut source)

                    return (0, n // 2)  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_check_0 = False  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #58 (line in Coconut source)
                n = _coconut_sentinel  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #58 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                n = _coconut_match_set_name_n  #58 (line in Coconut source)
                if n % 3 == 2:  #58 (line in Coconut source)

                    return ((n - 2) // 3, 1)  #58 (line in Coconut source)
                else:  #58 (line in Coconut source)
                    _coconut_match_check_0 = False  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #59 (line in Coconut source)
                n = _coconut_sentinel  #59 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #59 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                n = _coconut_match_set_name_n  #59 (line in Coconut source)

                return ((n - 4) // 3, 2)  #59 (line in Coconut source)



        if _coconut_match_check_0 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dashes:', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




@lazy  #62 (line in Coconut source)
@do  #63 (line in Coconut source)
async def _dash() -> InlineParser[T.Any]:  #64 (line in Coconut source)
    n = len(await symbols("-"))  #65 (line in Coconut source)
    await guard_(n >= 2)  #66 (line in Coconut source)
    output = await getOutput  #67 (line in Coconut source)
    em, en = _dashes(n)  #68 (line in Coconut source)
    return pure(reduce(mappend, map(_coconut_partial(str_, output), "—" * em + "–" * en)))  #69 (line in Coconut source)


#: pDash :: (Monad m, IsInline a) => InlineParser m a

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dash)  #62 (line in Coconut source)


pDash: InlineParser[T.Any] = try_(_dash)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)

#: smartPunctuationSpec :: (Monad m, IsBlock il bl, IsInline il, HasQuoted il) => SyntaxSpec m il bl
smartPunctuationSpec = SyntaxSpec(  #76 (line in Coconut source)
    syntaxFormattingSpecs=[  #77 (line in Coconut source)
        FormattingSpec("'", False, False, Just(singleQuoted), nothing, "’"),  #78 (line in Coconut source)
        FormattingSpec('"', False, False, Just(doubleQuoted), nothing, "“")],  #79 (line in Coconut source)
    syntaxInlineParsers=[startsWith([Symbol("."),], pEllipses), startsWith([Symbol("-"),], pDash)])  #81 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "singleQuoted",  #86 (line in Coconut source)
    "doubleQuoted",  #87 (line in Coconut source)
    "pEllipses",  #88 (line in Coconut source)
    "pDash",  #89 (line in Coconut source)
    "smartPunctuationSpec"]  #90 (line in Coconut source)
