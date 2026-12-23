#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda6addce

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/System/Console/Terminfo/Base.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Terminfo.Base: what a terminal can do, and what to write to
it to make it do so, from the system's terminfo database.

This reads the database's files itself, so any number of terminals can be
asked about at once. Output is a str here: Haskell's TermOutput also holds
delays for slow terminals ("$<5>"), which are left out.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



import os as _os  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)
import struct as _struct  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.classes import Monadic  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)


class SetupTermError(Exception):  #20 (line in Coconut source)
    """
    data SetupTermError; instance Exception SetupTermError
    -- there's nothing about this terminal in the database
    """  #24 (line in Coconut source)

    def __str__(self) -> str:  #26 (line in Coconut source)
        return f"setupTerm: {self.args[0]}"  #26 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)

class Terminal(_coconut.typing.NamedTuple("Terminal", [("name", 'str'), ("flags", 'frozenset[str]'), ("numbers", 'T.Any'), ("strings", 'T.Any')])):  #29 (line in Coconut source)
    """data Terminal -- everything that's known about a terminal"""  #30 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name', 'flags', 'numbers', 'strings')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        name: str  #29 (line in Coconut source)
        flags: frozenset[str]  #29 (line in Coconut source)
        numbers: T.Any  #29 (line in Coconut source)
        strings: T.Any  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, flags, numbers, strings,) = _coconut.data_field_getters(4)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    def __repr__(self) -> str:  #32 (line in Coconut source)
        return f"<Terminal {self.name}>"  #32 (line in Coconut source)


# The order that a compiled entry has its capabilities in (which is that of
#  <term.h>).


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'flags', 'numbers', 'strings'))  #32 (line in Coconut source)

_flag_names = """
    bw am xsb xhp xenl eo gn hc km hs in da db mir msgr os eslok xt hz ul xon nxon mc5i chts nrrmc npc ndscr ccc bce
    hls xhpa crxm daisy xvpa sam cpix lpix
""".split()  #41 (line in Coconut source)

_number_names = """
    cols it lines lm xmc pb vt wsl nlab lh lw ma wnum colors pairs ncv bufsz spinv spinh maddr mjump mcs mls npins orc
    orl orhi orvi cps widcs btns bitwin bitype
""".split()  #46 (line in Coconut source)

_string_names = """
    cbt bel cr csr tbc clear el ed hpa cmdch cup cud1 home civis cub1 mrcup cnorm cuf1 ll cuu1 cvvis dch1 dl1 dsl hd
    smacs blink bold smcup smdc dim smir invis prot rev smso smul ech rmacs sgr0 rmcup rmdc rmir rmso rmul flash ff fsl
    is1 is2 is3 if ich1 il1 ip kbs ktbc kclr kctab kdch1 kdl1 kcud1 krmir kel ked kf0 kf1 kf10 kf2 kf3 kf4 kf5 kf6 kf7
    kf8 kf9 khome kich1 kil1 kcub1 kll knp kpp kcuf1 kind kri khts kcuu1 rmkx smkx lf0 lf1 lf10 lf2 lf3 lf4 lf5 lf6 lf7
    lf8 lf9 rmm smm nel pad dch dl cud ich indn il cub cuf rin cuu pfkey pfloc pfx mc0 mc4 mc5 rep rs1 rs2 rs3 rf rc
    vpa sc ind ri sgr hts wind ht tsl uc hu iprog ka1 ka3 kb2 kc1 kc3 mc5p rmp acsc pln kcbt smxon rmxon smam rmam xonc
    xoffc enacs smln rmln kbeg kcan kclo kcmd kcpy kcrt kend kent kext kfnd khlp kmrk kmsg kmov knxt kopn kopt kprv
    kprt krdo kref krfr krpl krst kres ksav kspd kund kBEG kCAN kCMD kCPY kCRT kDC kDL kslt kEND kEOL kEXT kFND kHLP
    kHOM kIC kLFT kMSG kMOV kNXT kOPT kPRV kPRT kRDO kRPL kRIT kRES kSAV kSPD kUND rfi kf11 kf12 kf13 kf14 kf15 kf16
    kf17 kf18 kf19 kf20 kf21 kf22 kf23 kf24 kf25 kf26 kf27 kf28 kf29 kf30 kf31 kf32 kf33 kf34 kf35 kf36 kf37 kf38 kf39
    kf40 kf41 kf42 kf43 kf44 kf45 kf46 kf47 kf48 kf49 kf50 kf51 kf52 kf53 kf54 kf55 kf56 kf57 kf58 kf59 kf60 kf61 kf62
    kf63 el1 mgc smgl smgr fln sclk dclk rmclk cwin wingo hup dial qdial tone pulse hook pause wait u0 u1 u2 u3 u4 u5
    u6 u7 u8 u9 op oc initc initp scp setf setb cpi lpi chr cvr defc swidm sdrfq sitm slm smicm snlq snrmq sshm ssubm
    ssupm sum rwidm ritm rlm rmicm rshm rsubm rsupm rum mhpa mcud1 mcub1 mcuf1 mvpa mcuu1 porder mcud mcub mcuf mcuu
    scs smgb smgbp smglp smgrp smgt smgtp sbim scsd rbim rcsd subcs supcs docr zerom csnm kmous minfo reqmp getm setaf
    setab pfxl devt csin s0ds s1ds s2ds s3ds smglr smgtb birep binel bicr colornm defbi endbi setcolor slines dispc
    smpch rmpch smsc rmsc pctrm scesc scesa ehhlm elhlm elohlm erhlm ethlm evhlm sgr1 slength
""".split()  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _numbers_at(form: str, content: bytes, start: int, amount: int) -> T.Tuple[int, ...]:  #69 (line in Coconut source)
    return _coconut_tail_call_of(_struct.unpack_from)(f"<{amount}{form}", content, start)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers_at)  #69 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _string_at(table: bytes, offset: int) -> str:  #73 (line in Coconut source)
    return _coconut_tail_call_of(table[offset:].partition(b"\0")[0].decode)("latin-1")  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_at)  #73 (line in Coconut source)


def _even(n: int) -> int:  #76 (line in Coconut source)
    return n + n % 2  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_even)  #76 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _entry(name: str, content: bytes) -> Terminal:  #79 (line in Coconut source)
    """What's in a compiled entry, whose layout is that of ncurses."""  #80 (line in Coconut source)
    form, size = ("i", 4) if content[:2] == b"\x1e\x02" else ("h", 2)  #81 (line in Coconut source)
    names, flags, numbers, strings, length = _numbers_at("h", content, 2, 5)  #82 (line in Coconut source)
    flags_at = 12 + names  #83 (line in Coconut source)
    numbers_at = _even(flags_at + flags)  #84 (line in Coconut source)
    strings_at = numbers_at + size * numbers  #85 (line in Coconut source)
    table_at = strings_at + 2 * strings  #86 (line in Coconut source)
    table = content[table_at:table_at + length]  #87 (line in Coconut source)
    first = Terminal(  #88 (line in Coconut source)
        name,  #89 (line in Coconut source)
        frozenset((n for n, on in zip(_flag_names, content[flags_at:flags_at + flags]) if on == 1)),  #90 (line in Coconut source)
        frozendict(((n, x) for n, x in zip(_number_names, _numbers_at(form, content, numbers_at, numbers)) if x >= 0)),  #91 (line in Coconut source)
        frozendict(  #92 (line in Coconut source)
            ((n, _string_at(table, at))  #93 (line in Coconut source)
            for n, at in zip(_string_names, _numbers_at("h", content, strings_at, strings))  #94 (line in Coconut source)
            if at >= 0)))  #95 (line in Coconut source)
    return _coconut_tail_call_of(_with_extensions)(first, form, size, content[_even(table_at + length):])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #79 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _with_extensions(terminal: Terminal, form: str, size: int, content: bytes) -> Terminal:  #101 (line in Coconut source)
    """The capabilities that have their names in the entry, such as smxx."""  #102 (line in Coconut source)
    if len(content) < 10:  #103 (line in Coconut source)
        return terminal  #104 (line in Coconut source)
    flags, numbers, strings, _, _ = _numbers_at("h", content, 0, 5)  #105 (line in Coconut source)
    numbers_at = _even(10 + flags)  #106 (line in Coconut source)
    strings_at = numbers_at + size * numbers  #107 (line in Coconut source)
    names_at = strings_at + 2 * strings  #108 (line in Coconut source)
    table = content[names_at + 2 * (flags + numbers + strings):]  #109 (line in Coconut source)
    offsets = _numbers_at("h", content, strings_at, strings)  #110 (line in Coconut source)
# the names come after the last of the strings
    after = max((at + len(_string_at(table, at)) + 1 for at in offsets if at >= 0), default=0)  #112 (line in Coconut source)
    names = [_string_at(table, after + at) for at in _numbers_at("h", content, names_at, flags + numbers + strings)]  #113 (line in Coconut source)
    return _coconut_tail_call_of(terminal._replace)(  #114 (line in Coconut source)
        flags=terminal.flags | frozenset((n for n, on in zip(names, content[10:10 + flags]) if on == 1)),  #115 (line in Coconut source)
        numbers=terminal.numbers  #116 (line in Coconut source)
        | {n: x for n, x in zip(names[flags:], _numbers_at(form, content, numbers_at, numbers)) if x >= 0},  #117 (line in Coconut source)
        strings=terminal.strings  #118 (line in Coconut source)
        | {n: _string_at(table, at) for n, at in zip(names[flags + numbers:], offsets) if at >= 0})  #119 (line in Coconut source)


#: What nearly every terminal is like now, for a system without a database.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_extensions)  #101 (line in Coconut source)


_xterm = Terminal(  #124 (line in Coconut source)
    "xterm-256color",  #125 (line in Coconut source)
    frozenset(["am", "xenl", "bce", "km", "mir", "msgr", "npc"]),  #126 (line in Coconut source)
    frozendict(cols=80, lines=24, colors=256, pairs=65536, it=8),  #127 (line in Coconut source)
    frozendict(  #128 (line in Coconut source)
        bel="\a",  #129 (line in Coconut source)
        blink="\x1b[5m",  #130 (line in Coconut source)
        bold="\x1b[1m",  #131 (line in Coconut source)
        cbt="\x1b[Z",  #132 (line in Coconut source)
        civis="\x1b[?25l",  #133 (line in Coconut source)
        clear="\x1b[H\x1b[2J",  #134 (line in Coconut source)
        cnorm="\x1b[?12l\x1b[?25h",  #135 (line in Coconut source)
        cr="\r",  #136 (line in Coconut source)
        cub="\x1b[%p1%dD",  #137 (line in Coconut source)
        cub1="\b",  #138 (line in Coconut source)
        cud="\x1b[%p1%dB",  #139 (line in Coconut source)
        cud1="\n",  #140 (line in Coconut source)
        cuf="\x1b[%p1%dC",  #141 (line in Coconut source)
        cuf1="\x1b[C",  #142 (line in Coconut source)
        cup="\x1b[%i%p1%d;%p2%dH",  #143 (line in Coconut source)
        cuu="\x1b[%p1%dA",  #144 (line in Coconut source)
        cuu1="\x1b[A",  #145 (line in Coconut source)
        dim="\x1b[2m",  #146 (line in Coconut source)
        ed="\x1b[J",  #147 (line in Coconut source)
        el="\x1b[K",  #148 (line in Coconut source)
        el1="\x1b[1K",  #149 (line in Coconut source)
        home="\x1b[H",  #150 (line in Coconut source)
        hpa="\x1b[%i%p1%dG",  #151 (line in Coconut source)
        ind="\n",  #152 (line in Coconut source)
        invis="\x1b[8m",  #153 (line in Coconut source)
        kDC="\x1b[3;2~",  #154 (line in Coconut source)
        kEND="\x1b[1;2F",  #155 (line in Coconut source)
        kHOM="\x1b[1;2H",  #156 (line in Coconut source)
        kIC="\x1b[2;2~",  #157 (line in Coconut source)
        kLFT="\x1b[1;2D",  #158 (line in Coconut source)
        kRIT="\x1b[1;2C",  #159 (line in Coconut source)
        kbs="\x7f",  #160 (line in Coconut source)
        kcbt="\x1b[Z",  #161 (line in Coconut source)
        kcub1="\x1bOD",  #162 (line in Coconut source)
        kcud1="\x1bOB",  #163 (line in Coconut source)
        kcuf1="\x1bOC",  #164 (line in Coconut source)
        kcuu1="\x1bOA",  #165 (line in Coconut source)
        kdch1="\x1b[3~",  #166 (line in Coconut source)
        kend="\x1bOF",  #167 (line in Coconut source)
        kent="\x1bOM",  #168 (line in Coconut source)
        kf1="\x1bOP",  #169 (line in Coconut source)
        kf10="\x1b[21~",  #170 (line in Coconut source)
        kf11="\x1b[23~",  #171 (line in Coconut source)
        kf12="\x1b[24~",  #172 (line in Coconut source)
        kf2="\x1bOQ",  #173 (line in Coconut source)
        kf3="\x1bOR",  #174 (line in Coconut source)
        kf4="\x1bOS",  #175 (line in Coconut source)
        kf5="\x1b[15~",  #176 (line in Coconut source)
        kf6="\x1b[17~",  #177 (line in Coconut source)
        kf7="\x1b[18~",  #178 (line in Coconut source)
        kf8="\x1b[19~",  #179 (line in Coconut source)
        kf9="\x1b[20~",  #180 (line in Coconut source)
        khome="\x1bOH",  #181 (line in Coconut source)
        kich1="\x1b[2~",  #182 (line in Coconut source)
        knp="\x1b[6~",  #183 (line in Coconut source)
        kpp="\x1b[5~",  #184 (line in Coconut source)
        op="\x1b[39;49m",  #185 (line in Coconut source)
        rev="\x1b[7m",  #186 (line in Coconut source)
        ri="\x1bM",  #187 (line in Coconut source)
        ritm="\x1b[23m",  #188 (line in Coconut source)
        rmcup="\x1b[?1049l",  #189 (line in Coconut source)
        rmkx="\x1b[?1l\x1b>",  #190 (line in Coconut source)
        rmso="\x1b[27m",  #191 (line in Coconut source)
        rmul="\x1b[24m",  #192 (line in Coconut source)
        rmxx="\x1b[29m",  #193 (line in Coconut source)
        setab="\x1b[%?%p1%{8}%<%t4%p1%d%e%p1%{16}%<%t10%p1%{8}%-%d%e48;5;%p1%d%;m",  #194 (line in Coconut source)
        setaf="\x1b[%?%p1%{8}%<%t3%p1%d%e%p1%{16}%<%t9%p1%{8}%-%d%e38;5;%p1%d%;m",  #195 (line in Coconut source)
        sgr="%?%p9%t\x1b(0%e\x1b(B%;\x1b[0%?%p6%t;1%;%?%p5%t;2%;%?%p2%t;4%;%?%p1%p3%|%t;7%;%?%p4%t;5%;%?%p7%t;8%;m",  #196 (line in Coconut source)
        sgr0="\x1b(B\x1b[m",  #197 (line in Coconut source)
        sitm="\x1b[3m",  #198 (line in Coconut source)
        smcup="\x1b[?1049h",  #199 (line in Coconut source)
        smkx="\x1b[?1h\x1b=",  #200 (line in Coconut source)
        smso="\x1b[7m",  #201 (line in Coconut source)
        smul="\x1b[4m",  #202 (line in Coconut source)
        smxx="\x1b[9m",  #203 (line in Coconut source)
        vpa="\x1b[%i%p1%dd"))  #204 (line in Coconut source)


def _directories() -> T.List[str]:  #209 (line in Coconut source)
    """Where the database can be, in the order to look."""  #210 (line in Coconut source)
    listed = _os.environ.get("TERMINFO_DIRS", "").split(":")  #211 (line in Coconut source)
    usual = ["/etc/terminfo", "/lib/terminfo", "/usr/share/terminfo", "/usr/lib/terminfo", "/usr/local/share/terminfo"]  #212 (line in Coconut source)
    return [  #213 (line in Coconut source)
        path  #214 (line in Coconut source)
        for path in (  #215 (line in Coconut source)
            _os.environ.get("TERMINFO", ""),  #216 (line in Coconut source)
            _os.path.join(_os.path.expanduser("~"), ".terminfo"),  #217 (line in Coconut source)
            *listed,  #218 (line in Coconut source)
            *usual)  #219 (line in Coconut source)
        if path]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directories)  #209 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _find(term: str) -> Terminal:  #225 (line in Coconut source)
# (an entry is in a directory for its name's first letter, or for that
#  letter's code on macOS)
    paths = [  #228 (line in Coconut source)
        _os.path.join(directory, first, term)  #229 (line in Coconut source)
        for directory in _directories()  #230 (line in Coconut source)
        for first in (term[:1], f"{ord(term[:1]):x}")  #231 (line in Coconut source)
        ] if term and "/" not in term and not term.startswith(".") else []  #232 (line in Coconut source)
    found = next((path for path in paths if _os.path.isfile(path)), None)  #233 (line in Coconut source)
    if found is not None:  #234 (line in Coconut source)
        with open(found, "rb") as file:  #235 (line in Coconut source)
            return _entry(term, file.read())  #236 (line in Coconut source)
    if term.startswith(("xterm", "screen", "tmux", "rxvt", "vte", "alacritty", "foot", "linux")):  #237 (line in Coconut source)
        return _coconut_tail_call_of(_xterm._replace)(name=term)  #238 (line in Coconut source)
    raise SetupTermError(f"Couldn't look up terminfo entry {term!r}")  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #225 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def setupTerm(term: str) -> IO[Terminal]:  #242 (line in Coconut source)
    """
    setupTerm :: String -> IO Terminal
    -- finds the terminal with a name, or throws a SetupTermError
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find(term))  #247 (line in Coconut source)


#: setupTermFromEnv :: IO Terminal -- the terminal that the environment variable TERM names
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setupTerm)  #242 (line in Coconut source)


setupTermFromEnv: IO[Terminal] = IO(lambda: _find(_os.environ.get("TERM", "") or "dumb"))  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)


# Strings with parameters are programs for a small stack machine.

class _Param(_coconut.typing.NamedTuple("_Param", [("index", 'int')])):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('index',)  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        index: int  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #256 (line in Coconut source)
class _Constant(_coconut.typing.NamedTuple("_Constant", [("value", 'int')])):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('value',)  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        value: int  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #257 (line in Coconut source)
class _Print(_coconut.typing.NamedTuple("_Print", [("spec", 'str')])):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('spec',)  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        spec: str  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec,) = _coconut.data_field_getters(1)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec',))  #258 (line in Coconut source)
class _Binary(_coconut.typing.NamedTuple("_Binary", [("op", 'str')])):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('op',)  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        op: str  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #259 (line in Coconut source)
class _Unary(_coconut.typing.NamedTuple("_Unary", [("op", 'str')])):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('op',)  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        op: str  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #260 (line in Coconut source)
class _SetVariable(_coconut.typing.NamedTuple("_SetVariable", [("name", 'str')])):  #261 (line in Coconut source)
    __slots__ = ()  #261 (line in Coconut source)
    _coconut_is_data = True  #261 (line in Coconut source)
    __match_args__ = ('name',)  #261 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #261 (line in Coconut source)
    def __eq__(self, other):  #261 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #261 (line in Coconut source)
    def __hash__(self):  #261 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        name: str  #261 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #261 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #261 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #261 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #261 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #261 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #261 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #261 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #261 (line in Coconut source)
class _GetVariable(_coconut.typing.NamedTuple("_GetVariable", [("name", 'str')])):  #262 (line in Coconut source)
    __slots__ = ()  #262 (line in Coconut source)
    _coconut_is_data = True  #262 (line in Coconut source)
    __match_args__ = ('name',)  #262 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #262 (line in Coconut source)
    def __eq__(self, other):  #262 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #262 (line in Coconut source)
    def __hash__(self):  #262 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #262 (line in Coconut source)
    if not TYPE_CHECKING:  #262 (line in Coconut source)
        name: str  #262 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #262 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #262 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #262 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #262 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #262 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #262 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #262 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #262 (line in Coconut source)
class _Increment(_coconut.collections.namedtuple("_Increment", ())):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ()  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)

class _Test(_coconut.typing.NamedTuple("_Test", [("condition", 'T.Any'), ("then", 'T.Any'), ("otherwise", 'T.Any')])):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('condition', 'then', 'otherwise')  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        condition: T.Any  #264 (line in Coconut source)
        then: T.Any  #264 (line in Coconut source)
        otherwise: T.Any  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (condition, then, otherwise,) = _coconut.data_field_getters(3)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('condition', 'then', 'otherwise'))  #264 (line in Coconut source)

if TYPE_CHECKING:  #266 (line in Coconut source)
    _Item = _coconut.TypeAliasType("_Item", '(_coconut.typing.Union[str, _Param, _Constant, _Print, _Binary, _Unary, _SetVariable, _GetVariable, _Increment, _Test])')  # type: _coconut.typing.TypeAlias  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    _Item = _coconut_type_alias('_Item', '(_coconut.typing.Union[str, _Param, _Constant, _Print, _Binary, _Unary, _SetVariable, _GetVariable, _Increment, _Test])', _coconut.globals())  #266 (line in Coconut source)


_padding = _re.compile(r"\$<[0-9.]+[*/]*>")  #270 (line in Coconut source)

_token = _re.compile(  #272 (line in Coconut source)
    r"%p(?P<param>[1-9])|%'(?P<char>.)'|%\{(?P<number>\d+)\}|%P(?P<set>[a-zA-Z])|%g(?P<get>[a-zA-Z])"  #273 (line in Coconut source)
    + r"|%(?P<increment>i)|%(?P<unary>[l!~])|%(?P<binary>[-+*/m&|^=><AO])|%(?P<control>[?te;])|%(?P<percent>%)"  #274 (line in Coconut source)
    + r"|%(?P<print>:?[-+# ]*\d*(?:\.\d+)?[doxXsc])|(?P<text>[^%]+|%)",  #275 (line in Coconut source)
    _re.DOTALL)  #276 (line in Coconut source)

_constructors: T.Dict[str, _coconut.typing.Callable[[str], _Item]] = {  #279 (line in Coconut source)
    "param": lambda n: _Param(int(n) - 1),  #280 (line in Coconut source)
    "char": lambda c: _Constant(ord(c)),  #281 (line in Coconut source)
    "number": lambda n: _Constant(int(n)),  #282 (line in Coconut source)
    "set": _SetVariable,  #283 (line in Coconut source)
    "get": _GetVariable,  #284 (line in Coconut source)
    "increment": lambda _: _Increment(),  #285 (line in Coconut source)
    "unary": _Unary,  #286 (line in Coconut source)
    "binary": _Binary,  #287 (line in Coconut source)
    "percent": ident,  #288 (line in Coconut source)
    "print": _Print,  #289 (line in Coconut source)
    "text": ident}  #290 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)


def _program(source: str) -> T.List[_Item]:  #294 (line in Coconut source)
    tokens = [(m.lastgroup or "text", m.group(m.lastgroup or 0)) for m in _token.finditer(_padding.sub("", source))]  #295 (line in Coconut source)
    return _items(tokens, 0, [])[0]  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program)  #294 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _items(tokens: T.List[(_coconut.typing.Tuple[str, str])], at: int, done: T.List[_Item]) -> (_coconut.typing.Tuple[T.List[_Item], int]):  #299 (line in Coconut source)
    """The items up to the one that ends this part, and where that is."""  #300 (line in Coconut source)
    while True:  #299 (line in Coconut source)
        if at >= len(tokens):  #301 (line in Coconut source)
            return done, at  #302 (line in Coconut source)
        kind, text = tokens[at]  #303 (line in Coconut source)
        if kind != "control":  #304 (line in Coconut source)
            try:  #305 (line in Coconut source)
                _coconut_tre_check_0 = _items is _coconut_recursive_func_0  #305 (line in Coconut source)
            except _coconut.NameError:  #305 (line in Coconut source)
                _coconut_tre_check_0 = False  #305 (line in Coconut source)
            if _coconut_tre_check_0:  #305 (line in Coconut source)
                (tokens, at, done,) = (tokens, at + 1, done + [_constructors[kind](text),],)  #305 (line in Coconut source)
                continue  #305 (line in Coconut source)
            else:  #305 (line in Coconut source)
                return _coconut_tail_call_of(_items)(tokens, at + 1, done + [_constructors[kind](text),])  #305 (line in Coconut source)

        if text != "?":  #306 (line in Coconut source)
            return done, at  #307 (line in Coconut source)
        test, after = _test(tokens, at + 1)  #308 (line in Coconut source)
        try:  #309 (line in Coconut source)
            _coconut_tre_check_0 = _items is _coconut_recursive_func_0  #309 (line in Coconut source)
        except _coconut.NameError:  #309 (line in Coconut source)
            _coconut_tre_check_0 = False  #309 (line in Coconut source)
        if _coconut_tre_check_0:  #309 (line in Coconut source)
            (tokens, at, done,) = (tokens, after, done + [test,],)  #309 (line in Coconut source)
            continue  #309 (line in Coconut source)
        else:  #309 (line in Coconut source)
            return _coconut_tail_call_of(_items)(tokens, after, done + [test,])  #309 (line in Coconut source)
        return None  #299 (line in Coconut source)


_coconut_recursive_func_0 = _items  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #299 (line in Coconut source)


def _test(tokens: T.List[(_coconut.typing.Tuple[str, str])], start: int) -> (_coconut.typing.Tuple[_Item, int]):  #312 (line in Coconut source)
    """What's after a %?, or the %e of another test: condition %t then %e otherwise %;"""  #313 (line in Coconut source)
    condition, then_at = _items(tokens, start, [])  #314 (line in Coconut source)
    if _control(tokens, then_at) != "t":  #315 (line in Coconut source)
# (it was the last otherwise, which has no condition)
        return _Test([_Constant(1),], condition, []), then_at + 1  #317 (line in Coconut source)
    then, end = _items(tokens, then_at + 1, [])  #318 (line in Coconut source)
    if _control(tokens, end) != "e":  #319 (line in Coconut source)
        return _Test(condition, then, []), end + 1  #320 (line in Coconut source)
    otherwise, after = _test(tokens, end + 1)  #321 (line in Coconut source)
    return _Test(condition, then, [otherwise,]), after  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test)  #312 (line in Coconut source)


def _control(tokens: T.List[(_coconut.typing.Tuple[str, str])], at: int) -> str:  #325 (line in Coconut source)
    return tokens[at][1] if at < len(tokens) else ";"  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_control)  #325 (line in Coconut source)


class _Machine(_coconut.typing.NamedTuple("_Machine", [("output", 'str'), ("stack", 'T.Tuple[int, ...]'), ("params", 'T.Tuple[int, ...]'), ("variables", 'T.Any')])):  #328 (line in Coconut source)
    __slots__ = ()  #328 (line in Coconut source)
    _coconut_is_data = True  #328 (line in Coconut source)
    __match_args__ = ('output', 'stack', 'params', 'variables')  #328 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #328 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #328 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #328 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #328 (line in Coconut source)
    def __eq__(self, other):  #328 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #328 (line in Coconut source)
    def __hash__(self):  #328 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #328 (line in Coconut source)
    if not TYPE_CHECKING:  #328 (line in Coconut source)
        output: str  #328 (line in Coconut source)
        stack: T.Tuple[int, ...]  #328 (line in Coconut source)
        params: T.Tuple[int, ...]  #328 (line in Coconut source)
        variables: T.Any  #328 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #328 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #328 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #328 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #328 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #328 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (output, stack, params, variables,) = _coconut.data_field_getters(4)  #328 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #328 (line in Coconut source)

    @_coconut_tco  #329 (line in Coconut source)
    def push(self, x: int) -> _Machine:  #329 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(stack=self.stack + (int(x),))  #329 (line in Coconut source)


    def pop(self) -> (_coconut.typing.Tuple[int, _Machine]):  #331 (line in Coconut source)
        return ((self.stack[-1], self._replace(stack=self.stack[:-1])) if self.stack else (0, self))  #333 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('output', 'stack', 'params', 'variables'))  #331 (line in Coconut source)

_binary: T.Dict[str, _coconut.typing.Callable[[int, int], int]] = {  #337 (line in Coconut source)
    "+": (_coconut.operator.add),  #338 (line in Coconut source)
    "-": (_coconut_minus),  #339 (line in Coconut source)
    "*": (_coconut.operator.mul),  #340 (line in Coconut source)
    "/": lambda a, b: a // b if b else 0,  #341 (line in Coconut source)
    "m": lambda a, b: a % b if b else 0,  #342 (line in Coconut source)
    "&": (_coconut.operator.and_),  #343 (line in Coconut source)
    "|": (_coconut.operator.or_),  #344 (line in Coconut source)
    "^": (_coconut.operator.xor),  #345 (line in Coconut source)
    "=": (_coconut.operator.eq),  #346 (line in Coconut source)
    ">": (_coconut.operator.gt),  #347 (line in Coconut source)
    "<": (_coconut.operator.lt),  #348 (line in Coconut source)
    "A": lambda a, b: bool(a and b),  #349 (line in Coconut source)
    "O": lambda a, b: bool(a or b)}  #350 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #337 (line in Coconut source)


if TYPE_CHECKING:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    def _step(machine: _Machine, item: _Item) -> _Machine:  #354 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    @_coconut_match_params('2 machine, item', {"machine": '_Machine', "item": '_Item', "return": '_Machine'})  #355 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #354 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #354 (line in Coconut source)
        if not _coconut_match_check_0:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
            if TYPE_CHECKING:  #356 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #356 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #356 (line in Coconut source)
                machine = _coconut_sentinel  #356 (line in Coconut source)
                text = _coconut_sentinel  #356 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("machine" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("machine")  #356 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #356 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_temp_0  #356 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #356 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_1  #356 (line in Coconut source)
                    if not _coconut_match_kwargs:  #356 (line in Coconut source)
                        _coconut_match_check_0 = True  #356 (line in Coconut source)
            if _coconut_match_check_0:  #356 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #356 (line in Coconut source)
                text = _coconut_match_set_name_text  #356 (line in Coconut source)

                return _coconut_tail_call_of(machine._replace)(output=machine.output + text)  #356 (line in Coconut source)

        if not _coconut_match_check_0:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #357 (line in Coconut source)
            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #357 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #357 (line in Coconut source)
                _coconut_match_set_name_index = _coconut_sentinel  #357 (line in Coconut source)
                machine = _coconut_sentinel  #357 (line in Coconut source)
                index = _coconut_sentinel  #357 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #357 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #357 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Param):  #357 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Param and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Param, '_Param', 1)  #357 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #357 (line in Coconut source)
                        _coconut_match_set_name_index = _coconut_match_temp_3[0]  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_0 = True  #357 (line in Coconut source)
            if _coconut_match_check_0:  #357 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #357 (line in Coconut source)
                index = _coconut_match_set_name_index  #357 (line in Coconut source)

                return _coconut_tail_call_of(machine.push)(machine.params[index])  #357 (line in Coconut source)

        if not _coconut_match_check_0:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #358 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #358 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #358 (line in Coconut source)
                machine = _coconut_sentinel  #358 (line in Coconut source)
                value = _coconut_sentinel  #358 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #358 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #358 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Constant):  #358 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Constant and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Constant, '_Constant', 1)  #358 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #358 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_5[0]  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_0 = True  #358 (line in Coconut source)
            if _coconut_match_check_0:  #358 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #358 (line in Coconut source)
                value = _coconut_match_set_name_value  #358 (line in Coconut source)

                return _coconut_tail_call_of(machine.push)(value)  #358 (line in Coconut source)

        if not _coconut_match_check_0:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #359 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #359 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_sentinel  #359 (line in Coconut source)
                machine = _coconut_sentinel  #359 (line in Coconut source)
                spec = _coconut_sentinel  #359 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #359 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #359 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Print):  #359 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Print and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _Print, '_Print', 1)  #359 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #359 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_7[0]  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_0 = True  #359 (line in Coconut source)
            if _coconut_match_check_0:  #359 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #359 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #359 (line in Coconut source)

                x, rest = machine.pop()  #360 (line in Coconut source)
                shown = chr(x) if spec == "c" else ("%" + spec.lstrip(":").replace("s", "d")) % x  #361 (line in Coconut source)
                return _coconut_tail_call_of(rest._replace)(output=rest.output + shown)  #362 (line in Coconut source)

        if not _coconut_match_check_0:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #363 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #363 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_sentinel  #363 (line in Coconut source)
                machine = _coconut_sentinel  #363 (line in Coconut source)
                op = _coconut_sentinel  #363 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #363 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Binary):  #363 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _Binary and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _Binary, '_Binary', 1)  #363 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #363 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_9[0]  #363 (line in Coconut source)
                        if not _coconut_match_kwargs:  #363 (line in Coconut source)
                            _coconut_match_check_0 = True  #363 (line in Coconut source)
            if _coconut_match_check_0:  #363 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #363 (line in Coconut source)
                op = _coconut_match_set_name_op  #363 (line in Coconut source)

                b, first = machine.pop()  #364 (line in Coconut source)
                a, second = first.pop()  #365 (line in Coconut source)
                return _coconut_tail_call_of(second.push)(_binary[op](a, b))  #366 (line in Coconut source)

        if not _coconut_match_check_0:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #367 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_sentinel  #367 (line in Coconut source)
                machine = _coconut_sentinel  #367 (line in Coconut source)
                op = _coconut_sentinel  #367 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #367 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #367 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #367 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Unary):  #367 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Unary and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, _Unary, '_Unary', 1)  #367 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #367 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_11[0]  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_0 = True  #367 (line in Coconut source)
            if _coconut_match_check_0:  #367 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #367 (line in Coconut source)
                op = _coconut_match_set_name_op  #367 (line in Coconut source)

                x, rest = machine.pop()  #368 (line in Coconut source)
                return _coconut_tail_call_of(rest.push)(int(not x) if op == "!" else ~x if op == "~" else len(str(x)))  #369 (line in Coconut source)

        if not _coconut_match_check_0:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #370 (line in Coconut source)
            if TYPE_CHECKING:  #370 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #370 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #370 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #370 (line in Coconut source)
                machine = _coconut_sentinel  #370 (line in Coconut source)
                name = _coconut_sentinel  #370 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #370 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #370 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _SetVariable):  #370 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _SetVariable and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _SetVariable, '_SetVariable', 1)  #370 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #370 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_0 = True  #370 (line in Coconut source)
            if _coconut_match_check_0:  #370 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #370 (line in Coconut source)
                name = _coconut_match_set_name_name  #370 (line in Coconut source)

                x, rest = machine.pop()  #371 (line in Coconut source)
                return _coconut_tail_call_of(rest._replace)(variables=rest.variables | {name: x})  #372 (line in Coconut source)

        if not _coconut_match_check_0:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #373 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #373 (line in Coconut source)
                machine = _coconut_sentinel  #373 (line in Coconut source)
                name = _coconut_sentinel  #373 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #373 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #373 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #373 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _GetVariable):  #373 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _GetVariable and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _GetVariable, '_GetVariable', 1)  #373 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #373 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #373 (line in Coconut source)
                        if not _coconut_match_kwargs:  #373 (line in Coconut source)
                            _coconut_match_check_0 = True  #373 (line in Coconut source)
            if _coconut_match_check_0:  #373 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #373 (line in Coconut source)
                name = _coconut_match_set_name_name  #373 (line in Coconut source)

                return _coconut_tail_call_of(machine.push)(machine.variables.get(name, 0))  #373 (line in Coconut source)

        if not _coconut_match_check_0:  #374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #374 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #374 (line in Coconut source)
                machine = _coconut_sentinel  #374 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #374 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #374 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #374 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Increment):  #374 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Increment and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, _Increment, '_Increment', 0)  #374 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #374 (line in Coconut source)
                        if not _coconut_match_kwargs:  #374 (line in Coconut source)
                            _coconut_match_check_0 = True  #374 (line in Coconut source)
            if _coconut_match_check_0:  #374 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #374 (line in Coconut source)

                return _coconut_tail_call_of(machine._replace)(  #374 (line in Coconut source)
                    params=(machine.params[0] + 1, machine.params[1] + 1) + machine.params[2:])  #375 (line in Coconut source)

        if not _coconut_match_check_0:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_condition = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_then = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #377 (line in Coconut source)
                machine = _coconut_sentinel  #377 (line in Coconut source)
                condition = _coconut_sentinel  #377 (line in Coconut source)
                then = _coconut_sentinel  #377 (line in Coconut source)
                otherwise = _coconut_sentinel  #377 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #377 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Test):  #377 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Test and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, _Test, '_Test', 3)  #377 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #377 (line in Coconut source)
                        _coconut_match_set_name_condition = _coconut_match_temp_19[0]  #377 (line in Coconut source)
                        _coconut_match_set_name_then = _coconut_match_temp_19[1]  #377 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_19[2]  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_0 = True  #377 (line in Coconut source)
            if _coconut_match_check_0:  #377 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #377 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #377 (line in Coconut source)
                then = _coconut_match_set_name_then  #377 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #377 (line in Coconut source)

                x, rest = reduce(_step, condition, machine).pop()  #378 (line in Coconut source)
                return reduce(_step, then if x else otherwise, rest)  #379 (line in Coconut source)



        if _coconut_match_check_0 is False:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step:', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)




@memoize(4096)  #382 (line in Coconut source)
def _run_program(source: str, params: T.Tuple[int, ...]) -> str:  #383 (line in Coconut source)
    return reduce(_step, _program(source), _Machine("", (), params + (0,) * (9 - len(params)), frozendict())).output  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_program)  #382 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def tParm(source: str, *params: int) -> str:  #387 (line in Coconut source)
    """
    tParm :: String -> [Int] -> String
    -- what a capability's string is with its parameters:
    --  tParm("\\x1b[%i%p1%d;%p2%dH", 4, 9) is "\\x1b[5;10H"
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(_run_program)(source, params)  #393 (line in Coconut source)


# Capabilities


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tParm)  #387 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #402 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #404 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #416 (line in Coconut source)
if TYPE_CHECKING:  #399 (line in Coconut source)
    class _coconut_data_fields_Capability(_coconut.typing.Tuple['_coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
        __match_args__ = ('look',)  #399 (line in Coconut source)
        def __new__(cls, look: '_coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]'):  #399 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #399 (line in Coconut source)
        @_coconut.property  #399 (line in Coconut source)
        def look(self) -> '_coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]':  #399 (line in Coconut source)
            raise _coconut.NotImplementedError()  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    class _coconut_data_fields_Capability(_coconut.typing.NamedTuple("Capability", [("look", '_coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
        __slots__ = ()  #399 (line in Coconut source)
class Capability(_coconut_data_fields_Capability[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
    """newtype Capability a; instance MonadPlus Capability -- something that a terminal may be able to do"""  #400 (line in Coconut source)
    __slots__ = ()  #399 (line in Coconut source)
    _coconut_is_data = True  #399 (line in Coconut source)
    __match_args__ = ('look',)  #399 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #399 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #399 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #399 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #399 (line in Coconut source)
    def __eq__(self, other):  #399 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #399 (line in Coconut source)
    def __hash__(self):  #399 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #399 (line in Coconut source)
    if not TYPE_CHECKING:  #399 (line in Coconut source)
        look: _coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]  #399 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #399 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #399 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #399 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #399 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (look,) = _coconut.data_field_getters(1)  #399 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #399 (line in Coconut source)

    @staticmethod  #401 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Capability[_coconut_typevar_B_0]:  #402 (line in Coconut source)
        return Capability(lambda _: Just(x))  #402 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Capability[_coconut_typevar_B_1]:  #404 (line in Coconut source)
        return Capability(lambda t: self.look(t).__fmap__(func))  #404 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Capability[_coconut_typevar_B_2]]) -> Capability[_coconut_typevar_B_2]:  #406 (line in Coconut source)
        return Capability(  #406 (line in Coconut source)
            lambda t: self.look(t).__bind__(lambda x: func(x).look(t)))  #407 (line in Coconut source)


    @staticmethod  #410 (line in Coconut source)
    def __empty__() -> Capability[T.Any]:  #411 (line in Coconut source)
        return Capability(lambda _: nothing)  #411 (line in Coconut source)


    @staticmethod  #413 (line in Coconut source)
    def __fail__(msg: str) -> Capability[T.Any]:  #414 (line in Coconut source)
        return Capability(lambda _: nothing)  #414 (line in Coconut source)


    def __alt__(self, other: Capability[_coconut_typevar_B_3]) -> Capability[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #416 (line in Coconut source)
        return Capability(  #416 (line in Coconut source)
            lambda t: self.look(t).__alt__(other.look(t)))  #417 (line in Coconut source)


    def __repr__(self) -> str:  #420 (line in Coconut source)
        return "<Capability>"  #420 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('look',))  #420 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #423 (line in Coconut source)

@_coconut_tco  #423 (line in Coconut source)
def getCapability(terminal: Terminal, capability: Capability[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #423 (line in Coconut source)
    """getCapability :: Terminal -> Capability a -> Maybe a"""  #424 (line in Coconut source)
    return _coconut_tail_call_of(capability.look)(terminal)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCapability)  #423 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #428 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #428 (line in Coconut source)
    if x is None:  #428 (line in Coconut source)
        return nothing  #428 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #428 (line in Coconut source)


def tiGetFlag(name: str) -> Capability[bool]:  #431 (line in Coconut source)
    """tiGetFlag :: String -> Capability Bool"""  #432 (line in Coconut source)
    return Capability(lambda t: Just(name in t.flags))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetFlag)  #431 (line in Coconut source)


def tiGuardFlag(name: str) -> Capability[Unit]:  #436 (line in Coconut source)
    """tiGuardFlag :: String -> Capability ()"""  #437 (line in Coconut source)
    return Capability(lambda t: Just(()) if name in t.flags else nothing)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGuardFlag)  #436 (line in Coconut source)


def tiGetNum(name: str) -> Capability[int]:  #441 (line in Coconut source)
    """tiGetNum :: String -> Capability Int"""  #442 (line in Coconut source)
    return Capability(lambda t: _maybe(t.numbers.get(name)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetNum)  #441 (line in Coconut source)


def tiGetStr(name: str) -> Capability[str]:  #446 (line in Coconut source)
    """
    tiGetStr :: String -> Capability String
    -- as it is in the database, with any parameters (%p1) and delays
    """  #450 (line in Coconut source)
    return Capability(lambda t: _maybe(t.strings.get(name)))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetStr)  #446 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def tiGetOutput1(name: str) -> Capability[str]:  #454 (line in Coconut source)
    """tiGetOutput1 :: TermStr s => String -> Capability s -- what to write, for one that has no parameters"""  #455 (line in Coconut source)
    return _coconut_tail_call_of(tiGetStr(name).__fmap__)(tParm)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetOutput1)  #454 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def tiGetOutput(name: str) -> Capability[_coconut.typing.Callable[..., str]]:  #459 (line in Coconut source)
    """
    tiGetOutput :: String -> Capability ([Int] -> LinesAffected -> TermOutput)
    -- a function that makes what to write from the parameters
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(tiGetStr(name).__fmap__)(lambda source: lambda *params: tParm(source, *params))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetOutput)  #459 (line in Coconut source)


__all__ = [  #467 (line in Coconut source)
    "SetupTermError",  #468 (line in Coconut source)
    "Terminal",  #469 (line in Coconut source)
    "setupTerm",  #470 (line in Coconut source)
    "setupTermFromEnv",  #471 (line in Coconut source)
    "tParm",  #472 (line in Coconut source)
    "Capability",  #473 (line in Coconut source)
    "getCapability",  #474 (line in Coconut source)
    "tiGetFlag",  #475 (line in Coconut source)
    "tiGuardFlag",  #476 (line in Coconut source)
    "tiGetNum",  #477 (line in Coconut source)
    "tiGetStr",  #478 (line in Coconut source)
    "tiGetOutput1",  #479 (line in Coconut source)
    "tiGetOutput"]  #480 (line in Coconut source)
