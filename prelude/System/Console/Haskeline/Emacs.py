#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4422240e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/Emacs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""System.Console.Haskeline.Emacs: the keys that Emacs users expect, which are the default ones."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.operators import _coconut_op_U3e_U3d_U3e  # NOQA (used)  #5 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import Nothing  #6 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import CmdM  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import KeyMap  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Result  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import SimpleMove  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import change  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import changeFromChar  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import choiceCmd  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import clearScreenCmd  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import commandUndo  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import completionCmd  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import doAfter  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import finish  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import gets  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import historyBack  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import historyEnd  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import historyForward  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import historyStart  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyChoiceCmd  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyMap  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import killFromHelper  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import searchForPrefix  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import searchHistory  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import setState  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import try_  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Backspace  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Delete  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import DownKey  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import End  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Home  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import KillLine  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import LeftKey  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import RightKey  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import SearchForward  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import SearchReverse  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import UpKey  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlChar  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlKey  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import metaChar  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import metaKey  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleChar  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleKey  #33 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Graphemes  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import InsertMode  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import atStart  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import deleteNext  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import deletePrev  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import emptyIM  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import goLeft  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import goLeftUntil  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import goRight  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import goRightUntil  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertChar  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertGraphemes  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import mapBaseChars  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import moveToEnd  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import moveToStart  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import skipRight  #52 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import transposeChars  #52 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _is_alphanumeric(c: str) -> bool:  #73 (line in Coconut source)
    return _coconut_tail_call_of(c.isalnum)()  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_alphanumeric)  #73 (line in Coconut source)


def _isnt_alphanumeric(c: str) -> bool:  #76 (line in Coconut source)
    return not c.isalnum()  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isnt_alphanumeric)  #76 (line in Coconut source)


wordRight = _coconut_partial(goRightUntil, _coconut_partial(atStart, _isnt_alphanumeric))  #79 (line in Coconut source)
wordLeft = _coconut_partial(goLeftUntil, _coconut_partial(atStart, _is_alphanumeric))  #80 (line in Coconut source)
bigWordLeft = _coconut_lambda_partial(goLeftUntil, _coconut_lambda_partial(atStart, lambda c: not c.isspace()))  #81 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def modifyWord(func: _coconut.typing.Callable[[Graphemes], Graphemes], im: InsertMode) -> InsertMode:  #84 (line in Coconut source)
    """
    modifyWord :: ([Grapheme] -> [Grapheme]) -> InsertMode -> InsertMode
    -- the word after the cursor, which moves past it
    """  #88 (line in Coconut source)
    start = skipRight(_isnt_alphanumeric, im)  #89 (line in Coconut source)
    end = skipRight(_is_alphanumeric, start)  #90 (line in Coconut source)
    return _coconut_tail_call_of(InsertMode)(start.before + func(end.before[len(start.before):]), end.after)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyWord)  #84 (line in Coconut source)


def capitalize(word: Graphemes) -> Graphemes:  #94 (line in Coconut source)
    """
    capitalize :: [Grapheme] -> [Grapheme]
    """  #97 (line in Coconut source)
    return mapBaseChars(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), word[:1]) + word[1:]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capitalize)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def rotatePaste(im: InsertMode) -> CmdM[InsertMode]:  #101 (line in Coconut source)
    """
    rotatePaste :: InputCmd InsertMode InsertMode
    -- paste what was killed last or, with meta-y after it, what was before that
    """  #105 (line in Coconut source)

    @_coconut_tco  #107 (line in Coconut source)
    def loop(ring: T.Tuple[Graphemes, ...]) -> CmdM[InsertMode]:  #107 (line in Coconut source)
        @_coconut_tco  #108 (line in Coconut source)
        def _coconut_lambda_0(_: InsertMode):  #109 (line in Coconut source)
            return _coconut_tail_call_of(loop)((*ring[1:], ring[0]))  #109 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #108 (line in Coconut source)
            lambda: {"InsertMode": lambda: InsertMode})  #109 (line in Coconut source)



        return _coconut_tail_call_of(setState(insertGraphemes(ring[0], im)).__bind__)(try_(keyMap({  #108 (line in Coconut source)
            metaChar("y"): (_coconut_lambda_0)})))  #109 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(loop, None, lambda: {"T": lambda: T, "Graphemes": lambda: Graphemes, "CmdM": lambda: CmdM, "InsertMode": lambda: InsertMode})  #107 (line in Coconut source)


    return _coconut_tail_call_of(gets(((lambda _coconut_obj: _coconut_obj.killRing) if TYPE_CHECKING else _coconut.operator.attrgetter("killRing"))).__bind__)(lambda ring: loop(ring) if ring else Result(im))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotatePaste)  #101 (line in Coconut source)


simpleActions: KeyMap[_coconut.typing.Callable[[InsertMode], CmdM[InsertMode]]] = choiceCmd([  #115 (line in Coconut source)
    keyMap({  #116 (line in Coconut source)
        simpleKey(LeftKey()): change(goLeft),  #117 (line in Coconut source)
        simpleKey(RightKey()): change(goRight),  #118 (line in Coconut source)
        simpleKey(Backspace()): change(deletePrev),  #119 (line in Coconut source)
        simpleKey(Delete()): change(deleteNext),  #120 (line in Coconut source)
        simpleKey(UpKey()): historyBack,  #121 (line in Coconut source)
        simpleKey(DownKey()): historyForward,  #122 (line in Coconut source)
        simpleKey(SearchReverse()): _coconut_partial(searchForPrefix, False),  #123 (line in Coconut source)
        simpleKey(SearchForward()): _coconut_partial(searchForPrefix, True)}),  #124 (line in Coconut source)
    changeFromChar(insertChar),  #126 (line in Coconut source)
    completionCmd(simpleChar("\t")),  #127 (line in Coconut source)
    searchHistory])  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)

controlActions: KeyMap[_coconut.typing.Callable[[InsertMode], CmdM[InsertMode]]] = keyMap({  #131 (line in Coconut source)
    ctrlChar("a"): change(moveToStart),  #132 (line in Coconut source)
    ctrlChar("e"): change(moveToEnd),  #133 (line in Coconut source)
    ctrlChar("b"): change(goLeft),  #134 (line in Coconut source)
    ctrlChar("f"): change(goRight),  #135 (line in Coconut source)
    ctrlChar("l"): clearScreenCmd,  #136 (line in Coconut source)
    metaChar("f"): change(wordRight),  #137 (line in Coconut source)
    metaChar("b"): change(wordLeft),  #138 (line in Coconut source)
    ctrlKey(simpleKey(LeftKey())): change(wordLeft),  #139 (line in Coconut source)
    ctrlKey(simpleKey(RightKey())): change(wordRight),  #140 (line in Coconut source)
    metaChar("c"): change(_coconut_partial(modifyWord, capitalize)),  #141 (line in Coconut source)
    metaChar("l"): change(_coconut_lambda_partial(modifyWord, _coconut_lambda_partial(mapBaseChars, ((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))),  #142 (line in Coconut source)
    metaChar("u"): change(_coconut_lambda_partial(modifyWord, _coconut_lambda_partial(mapBaseChars, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))))),  #143 (line in Coconut source)
    ctrlChar("_"): commandUndo,  #144 (line in Coconut source)
    ctrlChar("x"): try_(  #145 (line in Coconut source)
        keyMap({ctrlChar("u"): commandUndo, simpleKey(KillLine()): commandUndo})),  #146 (line in Coconut source)
    ctrlChar("t"): change(transposeChars),  #148 (line in Coconut source)
    ctrlChar("p"): historyBack,  #149 (line in Coconut source)
    ctrlChar("n"): historyForward,  #150 (line in Coconut source)
    metaChar("<"): historyStart,  #151 (line in Coconut source)
    metaChar(">"): historyEnd,  #152 (line in Coconut source)
    simpleKey(Home()): change(moveToStart),  #153 (line in Coconut source)
    simpleKey(End()): change(moveToEnd),  #154 (line in Coconut source)
    ctrlChar("w"): killFromHelper(SimpleMove(bigWordLeft)),  #155 (line in Coconut source)
    metaKey(simpleKey(Backspace())): killFromHelper(SimpleMove(wordLeft)),  #156 (line in Coconut source)
    metaChar("d"): killFromHelper(SimpleMove(wordRight)),  #157 (line in Coconut source)
    ctrlChar("k"): killFromHelper(SimpleMove(moveToEnd)),  #158 (line in Coconut source)
    simpleKey(KillLine()): killFromHelper(SimpleMove(moveToStart)),  #159 (line in Coconut source)
    ctrlChar("y"): rotatePaste})  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _delete_or_end(im: InsertMode) -> CmdM[Maybe[str]]:  #164 (line in Coconut source)
    """What ctrl-d does: delete a character, or, if there aren't any and it isn't held down, end the input."""  #165 (line in Coconut source)
    if im == emptyIM:  #166 (line in Coconut source)
        return _coconut_tail_call_of(Result)(Nothing())  #166 (line in Coconut source)
    return _coconut_tail_call_of(change(deleteNext)(im).__bind__)(_just_delete)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete_or_end)  #164 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _just_delete(im: InsertMode) -> CmdM[Maybe[str]]:  #169 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([  #169 (line in Coconut source)
        keyMap({ctrlChar("d"): (_coconut_op_U3e_U3d_U3e)(change(deleteNext), _just_delete)}),  #170 (line in Coconut source)
        _emacs_keys])  #171 (line in Coconut source)
        )(im)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_just_delete)  #169 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def emacsCommands(im: InsertMode) -> CmdM[Maybe[str]]:  #175 (line in Coconut source)
    """
    emacsCommands :: InputKeyCmd InsertMode (Maybe String)
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([_emacs_keys,]))(im)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emacsCommands)  #175 (line in Coconut source)


_emacs_keys: KeyMap[_coconut.typing.Callable[[InsertMode], CmdM[Maybe[str]]]] = choiceCmd([  #182 (line in Coconut source)
    doAfter(choiceCmd([simpleActions, controlActions]), emacsCommands),  #183 (line in Coconut source)
    keyMap({simpleChar("\n"): finish, ctrlChar("d"): _delete_or_end})])  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


__all__ = [  #188 (line in Coconut source)
    "wordRight",  #189 (line in Coconut source)
    "wordLeft",  #190 (line in Coconut source)
    "bigWordLeft",  #191 (line in Coconut source)
    "modifyWord",  #192 (line in Coconut source)
    "capitalize",  #193 (line in Coconut source)
    "rotatePaste",  #194 (line in Coconut source)
    "simpleActions",  #195 (line in Coconut source)
    "controlActions",  #196 (line in Coconut source)
    "emacsCommands"]  #197 (line in Coconut source)
