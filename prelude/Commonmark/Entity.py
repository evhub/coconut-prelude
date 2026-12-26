#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4db3427f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Commonmark/Entity.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Entity: HTML's character references, such as `&copy;` and `&#169;`.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
import html.entities as _entities  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import either  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #11 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #11 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #11 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #11 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #12 (line in Coconut source)
from prelude.Commonmark.Tokens import WordChars  #12 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #12 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #13 (line in Coconut source)
from prelude.Text.Parsec import lazy  #13 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #13 (line in Coconut source)
from prelude.Text.Parsec import many  #13 (line in Coconut source)
from prelude.Text.Parsec import parse  #13 (line in Coconut source)
from prelude.Text.Parsec import try_  #13 (line in Coconut source)


def _char(code: int) -> str:  #16 (line in Coconut source)
    return "\ufffd" if code < 1 or code > 0x10FFFF else chr(code)  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char)  #16 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def _numeric(base: int, text: str) -> Maybe[str]:  #19 (line in Coconut source)
    _coconut_where_digits_0 = text.removesuffix(";")  #21 (line in Coconut source)


    if _all_digits(base, _coconut_where_digits_0):  #20 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_char(int(_coconut_where_digits_0, base)))  #20 (line in Coconut source)
    return nothing  #20 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numeric)  #19 (line in Coconut source)


def _all_digits(base: int, text: str) -> bool:  #24 (line in Coconut source)
    return bool(text) and set(text) <= set(  #25 (line in Coconut source)
        "0123456789" if base == 10 else "0123456789abcdefABCDEF")  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_digits)  #24 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def lookupEntity(name: str) -> Maybe[str]:  #30 (line in Coconut source)
        """
    lookupEntity :: Text -> Maybe Text
    -- the characters of an entity, from what's between "&" and ";"
    """  #30 (line in Coconut source)

        _coconut_case_item_0 = name  #36 (line in Coconut source)
        if _coconut.bool():  #36 (line in Coconut source)
            _coconut_case_digits_0 = _coconut_sentinel  #36 (line in Coconut source)
            return _numeric(16, _coconut_case_digits_0)  #36 (line in Coconut source)
        _coconut_case_item_1 = name  #37 (line in Coconut source)
        if _coconut.bool():  #37 (line in Coconut source)
            _coconut_case_digits_1 = _coconut_sentinel  #37 (line in Coconut source)
            return _numeric(16, _coconut_case_digits_1)  #37 (line in Coconut source)
        _coconut_case_item_2 = name  #38 (line in Coconut source)
        if _coconut.bool():  #38 (line in Coconut source)
            _coconut_case_digits_2 = _coconut_sentinel  #38 (line in Coconut source)
            return _numeric(10, _coconut_case_digits_2)  #38 (line in Coconut source)
        if name in _entities.html5:  #39 (line in Coconut source)
            return Just(_entities.html5[name])  #39 (line in Coconut source)
        return nothing  #40 (line in Coconut source)


else:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'Maybe[str]'})  #30 (line in Coconut source)
    def lookupEntity(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """
    lookupEntity :: Text -> Maybe Text
    -- the characters of an entity, from what's between "&" and ";"
    """  #30 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #30 (line in Coconut source)
        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("#x")):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0][2:]  #36 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_0  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #36 (line in Coconut source)

                return _coconut_tail_call_of(_numeric)(16, digits)  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("#X")):  #37 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0][2:]  #37 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_1  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #37 (line in Coconut source)

                return _coconut_tail_call_of(_numeric)(16, digits)  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("#")):  #38 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0][1:]  #38 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_2  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #38 (line in Coconut source)

                return _coconut_tail_call_of(_numeric)(10, digits)  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #39 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_3  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                name = _coconut_match_set_name_name  #39 (line in Coconut source)
                if name in _entities.html5:  #39 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(_entities.html5[name])  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)

                return nothing  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookupEntity', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




@lazy  #43 (line in Coconut source)
@do  #44 (line in Coconut source)
async def _char_entity() -> Parsec[T.List[Tok]]:  #45 (line in Coconut source)
    name = await satisfyWord(lambda name: name + ";" in _entities.html5)  #46 (line in Coconut source)
    return symbol(";").__fmap__(lambda semicolon: [name, semicolon])  #47 (line in Coconut source)


#: charEntity :: ParsecT [Tok] s m [Tok]
#: -- a named entity, without its "&"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_entity)  #43 (line in Coconut source)


charEntity: Parsec[T.List[Tok]] = _char_entity  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _is_number(word: str) -> bool:  #55 (line in Coconut source)
    if word[:1] in ("x", "X"):  #57 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            return len(word) <= 7 and _all_digits(16, word[1:])  #57 (line in Coconut source)
        else:  #57 (line in Coconut source)
            _coconut_tail_operand_0 = len(word) <= 7  #57 (line in Coconut source)
            if not _coconut_tail_operand_0:  #57 (line in Coconut source)
                return _coconut_tail_operand_0  #57 (line in Coconut source)
            return _coconut_tail_call_of(_all_digits)(16, word[1:])  #57 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        return len(word) <= 7 and _all_digits(10, word)  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_tail_operand_0 = len(word) <= 7  #58 (line in Coconut source)
        if not _coconut_tail_operand_0:  #58 (line in Coconut source)
            return _coconut_tail_operand_0  #58 (line in Coconut source)
        return _coconut_tail_call_of(_all_digits)(10, word)  #58 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #55 (line in Coconut source)


@lazy  #62 (line in Coconut source)
@do  #63 (line in Coconut source)
async def _num_entity() -> Parsec[T.List[Tok]]:  #64 (line in Coconut source)
    octothorpe = await symbol("#")  #65 (line in Coconut source)
    number = await satisfyWord(_is_number)  #66 (line in Coconut source)
    return symbol(";").__fmap__(lambda semicolon: [octothorpe, number, semicolon])  #67 (line in Coconut source)


#: numEntity :: ParsecT [Tok] s m [Tok]
#: -- a number of a character, without its "&"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_num_entity)  #62 (line in Coconut source)


numEntity: Parsec[T.List[Tok]] = _num_entity  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)


@lazy  #75 (line in Coconut source)
@do  #76 (line in Coconut source)
async def _entity() -> Parsec[Tok]:  #77 (line in Coconut source)
    pos = await getPosition  #78 (line in Coconut source)
    await symbol("&")  #79 (line in Coconut source)
    found = lookupEntity(untokenize(await numEntity.__alt__(charEntity)))  #80 (line in Coconut source)
    await guard_((isinstance)(found, Just))  #81 (line in Coconut source)
    return pure(Tok(WordChars(), pos, T.cast(Just[str], found).x))  #82 (line in Coconut source)


#: pEntity :: ParsecT [Tok] s m Tok
#: -- an entity, as a token of the characters that it's for

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entity)  #75 (line in Coconut source)


pEntity: Parsec[Tok] = try_(_entity)  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def unEntity(toks: _coconut.typing.Sequence[Tok]) -> str:  #90 (line in Coconut source)
    """
    unEntity :: [Tok] -> Text
    -- the text of toks, with the characters that entities are for
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(untokenize)(  #95 (line in Coconut source)
        either(const(toks), ident, parse(many(pEntity.__alt__(anyTok)), "", toks))  #96 (line in Coconut source)
        if any((tok.tokContents == "&" for tok in toks)) else toks)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unEntity)  #90 (line in Coconut source)


__all__ = [  #101 (line in Coconut source)
    "lookupEntity",  #102 (line in Coconut source)
    "charEntity",  #103 (line in Coconut source)
    "numEntity",  #104 (line in Coconut source)
    "pEntity",  #105 (line in Coconut source)
    "unEntity"]  #106 (line in Coconut source)
