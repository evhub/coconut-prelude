#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5af16507

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Console/Terminfo/Cursor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Terminfo.Cursor: moving the cursor.
"""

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



from prelude.base.classes import alt  #5 (line in Coconut source)
from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import Capability  #8 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetFlag  #8 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetNum  #8 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput  #8 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput1  #8 (line in Coconut source)

#: termLines, termColumns :: Capability Int -- the size of the screen, unless it can be changed
termLines: Capability[int] = tiGetNum("lines")  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)
termColumns: Capability[int] = tiGetNum("cols")  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)

#: autoRightMargin :: Capability Bool -- does the cursor go on to the next line at the end of one?
autoRightMargin: Capability[bool] = tiGetFlag("am")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)

#: autoLeftMargin :: Capability Bool -- does it go back to the one before?
autoLeftMargin: Capability[bool] = tiGetFlag("bw")  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)

#: wraparoundGlitch :: Capability Bool -- does it wait for another character to do so?
wraparoundGlitch: Capability[bool] = tiGetFlag("xenl")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)

#: carriageReturn :: TermStr s => Capability s -- to the start of the line
carriageReturn: Capability[str] = tiGetOutput1("cr")  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)

#: scrollForward, scrollReverse :: TermStr s => Capability s
scrollForward: Capability[str] = tiGetOutput1("ind")  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
scrollReverse: Capability[str] = tiGetOutput1("ri")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)

#: newline :: TermStr s => Capability s -- to the start of the next line
newline: Capability[str] = (alt)(tiGetOutput1("nel"), carriageReturn.__bind__(  #37 (line in Coconut source)
    lambda start: ((alt)(scrollForward, tiGetOutput1("cud1"))).__fmap__((_coconut_left_section(_coconut.operator.add, start)))))  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)

#: cursorDown1, cursorLeft1, cursorRight1, cursorUp1 :: TermStr s => Capability s
cursorDown1: Capability[str] = tiGetOutput1("cud1")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
cursorLeft1: Capability[str] = tiGetOutput1("cub1")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
cursorRight1: Capability[str] = tiGetOutput1("cuf1")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
cursorUp1: Capability[str] = tiGetOutput1("cuu1")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)

#: cursorDown, cursorLeft, cursorRight, cursorUp :: TermStr s => Capability (Int -> s)
cursorDown: Capability[_coconut.typing.Callable[[int], str]] = tiGetOutput("cud")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
cursorLeft: Capability[_coconut.typing.Callable[[int], str]] = tiGetOutput("cub")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
cursorRight: Capability[_coconut.typing.Callable[[int], str]] = tiGetOutput("cuf")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
cursorUp: Capability[_coconut.typing.Callable[[int], str]] = tiGetOutput("cuu")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)

#: cursorHome, cursorToLL :: TermStr s => Capability s -- to the upper left, or the lower left
cursorHome: Capability[str] = tiGetOutput1("home")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
cursorToLL: Capability[str] = tiGetOutput1("ll")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _move(  #58 (line in Coconut source)
    single: Capability[str],  #59 (line in Coconut source)
    several: Capability[_coconut.typing.Callable[[int], str]]  #60 (line in Coconut source)
    ) -> Capability[_coconut.typing.Callable[[int], str]]:  #61 (line in Coconut source)
    @do  #62 (line in Coconut source)
    async def both() -> Capability[_coconut.typing.Callable[[int], str]]:  #63 (line in Coconut source)
        one = await single  #64 (line in Coconut source)
        many = await several  #65 (line in Coconut source)
        return pure(lambda n: "" if n == 0 else one if n == 1 else many(n))  #66 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Capability": lambda: Capability, "_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #62 (line in Coconut source)


    return _coconut_tail_call_of((alt))((alt)(both(), several), single.__fmap__(lambda one: lambda n: one * n))  #68 (line in Coconut source)


# (a newline may also go to the start of the next line)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #58 (line in Coconut source)


_down1: Capability[str] = cursorDown1.__bind__(  #72 (line in Coconut source)
    lambda s: cursorDown1 if s != "\n" else Capability.__empty__())  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #72 (line in Coconut source)
    _coconut.globals())  #73 (line in Coconut source)

#: moveDown, moveLeft, moveRight, moveUp :: TermStr s => Capability (Int -> s) -- in as little as it takes
moveDown: Capability[_coconut.typing.Callable[[int], str]] = _move(_down1, cursorDown)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
moveLeft: Capability[_coconut.typing.Callable[[int], str]] = _move(cursorLeft1, cursorLeft)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
moveRight: Capability[_coconut.typing.Callable[[int], str]] = _move(cursorRight1, cursorRight)  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
moveUp: Capability[_coconut.typing.Callable[[int], str]] = _move(cursorUp1, cursorUp)  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("row", 'int'), ("col", 'int')])):  #83 (line in Coconut source)
    """data Point = Point {row, col :: Int}"""  #84 (line in Coconut source)


    #: cursorAddress :: TermStr s => Capability (Point -> s) -- to anywhere, from (0, 0) at the upper left
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('row', 'col')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        row: int  #83 (line in Coconut source)
        col: int  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (row, col,) = _coconut.data_field_getters(2)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('row', 'col'))  #83 (line in Coconut source)

cursorAddress: Capability[_coconut.typing.Callable[[Point], str]] = tiGetOutput("cup").__fmap__(  #88 (line in Coconut source)
    lambda go: lambda p: go(p.row, p.col))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)

#: columnAddress, rowAddress :: TermStr s => Capability (Int -> s)
columnAddress: Capability[_coconut.typing.Callable[[int], str]] = tiGetOutput("hpa")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
rowAddress: Capability[_coconut.typing.Callable[[int], str]] = tiGetOutput("vpa")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


__all__ = [  #97 (line in Coconut source)
    "termLines",  #98 (line in Coconut source)
    "termColumns",  #99 (line in Coconut source)
    "autoRightMargin",  #100 (line in Coconut source)
    "autoLeftMargin",  #101 (line in Coconut source)
    "wraparoundGlitch",  #102 (line in Coconut source)
    "carriageReturn",  #103 (line in Coconut source)
    "scrollForward",  #104 (line in Coconut source)
    "scrollReverse",  #105 (line in Coconut source)
    "newline",  #106 (line in Coconut source)
    "cursorDown1",  #107 (line in Coconut source)
    "cursorLeft1",  #108 (line in Coconut source)
    "cursorRight1",  #109 (line in Coconut source)
    "cursorUp1",  #110 (line in Coconut source)
    "cursorDown",  #111 (line in Coconut source)
    "cursorLeft",  #112 (line in Coconut source)
    "cursorRight",  #113 (line in Coconut source)
    "cursorUp",  #114 (line in Coconut source)
    "cursorHome",  #115 (line in Coconut source)
    "cursorToLL",  #116 (line in Coconut source)
    "moveDown",  #117 (line in Coconut source)
    "moveLeft",  #118 (line in Coconut source)
    "moveRight",  #119 (line in Coconut source)
    "moveUp",  #120 (line in Coconut source)
    "Point",  #121 (line in Coconut source)
    "cursorAddress",  #122 (line in Coconut source)
    "columnAddress",  #123 (line in Coconut source)
    "rowAddress"]  #124 (line in Coconut source)
