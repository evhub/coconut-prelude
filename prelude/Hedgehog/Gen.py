#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e3e5a3f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Hedgehog/Gen.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Gen: generators, which know how to shrink what they generate.

    from prelude.Hedgehog import Gen, Range

    data Person(name: str, age: int)

    person = liftA2(Person, Gen.string(Range.linear(1, 20), Gen.alpha), Gen.int(Range.linear(0, 100)))

    unIO(Gen.sample(person))
    unIO(Gen.printTree(Gen.int(Range.constant(0, 4))))

Haskell's generators that take no arguments, such as Gen.bool and Gen.alpha,
are plain values, and the ones that go by the type they give take it as an
argument, as in Gen.enumBounded(Ordering).

This module is the Gen that Hedgehog exports, so the type is Gen.Gen.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



from prelude.Hedgehog.Internal.State import parallel  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Hedgehog.Internal.State import sequential  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import Gen  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import GenT  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _bool as bool  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _bytes as bytes  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _filter  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _filter as filter  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _list as list  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _map as map  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _print as print  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _set as set  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import alpha  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import alphaNum  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import ascii as ascii  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import binit  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import bool_  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import choice  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import constant  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import digit  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import discard  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import either  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import either_  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import element  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import element_  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import ensure  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import enum  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import enumBounded  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import evalGen  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import freeze  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import frequency  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import generate  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import golden  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import hexit  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import integral  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import integral_  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import just  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import latin1  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import lower  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import mapMaybe  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import maybe  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import nonEmpty  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import octit  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import printTree  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import printTreeWith  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import printWith  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import prune  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import realFloat  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import realFrac_  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import recursive  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import renderTree  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import resize  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import sample  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import scale  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import seq  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import shrink  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import shuffle  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import shuffleSeq  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import sized  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import small  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import string  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subsequence  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subset  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subterm  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subterm2  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subterm3  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subtermList  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subtermM  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subtermM2  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import subtermM3  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import text  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import unicode  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import unicodeAll  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import upper  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import utf8  # NOQA (re-exported)  #21 (line in Coconut source)


#: int :: MonadGen m => Range Int -> m Int
#: -- (Haskell's int8, word16, and so on are the same as integral here,
#: --  since a range of Int8s gives Int8s)
int = integral  #101 (line in Coconut source)

int8 = int16 = int32 = int64 = integral  #103 (line in Coconut source)
word = word8 = word16 = word32 = word64 = integral  #104 (line in Coconut source)

#: float :: MonadGen m => Range Float -> m Float
float = realFloat  #107 (line in Coconut source)

double = realFloat  #109 (line in Coconut source)

# (for generators with effects, which are the same type here)
filterT = _filter  #112 (line in Coconut source)
mapMaybeT = mapMaybe  #113 (line in Coconut source)
justT = just  #114 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    "sequential",  #118 (line in Coconut source)
    "parallel",  #119 (line in Coconut source)
    "Gen",  #120 (line in Coconut source)
    "GenT",  #121 (line in Coconut source)
    "bool",  #122 (line in Coconut source)
    "bytes",  #123 (line in Coconut source)
    "filter",  #124 (line in Coconut source)
    "list",  #125 (line in Coconut source)
    "map",  #126 (line in Coconut source)
    "print",  #127 (line in Coconut source)
    "set",  #128 (line in Coconut source)
    "alpha",  #129 (line in Coconut source)
    "alphaNum",  #130 (line in Coconut source)
    "ascii",  #131 (line in Coconut source)
    "binit",  #132 (line in Coconut source)
    "bool_",  #133 (line in Coconut source)
    "choice",  #134 (line in Coconut source)
    "constant",  #135 (line in Coconut source)
    "digit",  #136 (line in Coconut source)
    "discard",  #137 (line in Coconut source)
    "either",  #138 (line in Coconut source)
    "either_",  #139 (line in Coconut source)
    "element",  #140 (line in Coconut source)
    "element_",  #141 (line in Coconut source)
    "ensure",  #142 (line in Coconut source)
    "enum",  #143 (line in Coconut source)
    "enumBounded",  #144 (line in Coconut source)
    "evalGen",  #145 (line in Coconut source)
    "freeze",  #146 (line in Coconut source)
    "frequency",  #147 (line in Coconut source)
    "generate",  #148 (line in Coconut source)
    "golden",  #149 (line in Coconut source)
    "hexit",  #150 (line in Coconut source)
    "integral",  #151 (line in Coconut source)
    "integral_",  #152 (line in Coconut source)
    "just",  #153 (line in Coconut source)
    "latin1",  #154 (line in Coconut source)
    "lower",  #155 (line in Coconut source)
    "mapMaybe",  #156 (line in Coconut source)
    "maybe",  #157 (line in Coconut source)
    "nonEmpty",  #158 (line in Coconut source)
    "octit",  #159 (line in Coconut source)
    "printTree",  #160 (line in Coconut source)
    "printTreeWith",  #161 (line in Coconut source)
    "printWith",  #162 (line in Coconut source)
    "prune",  #163 (line in Coconut source)
    "realFloat",  #164 (line in Coconut source)
    "realFrac_",  #165 (line in Coconut source)
    "recursive",  #166 (line in Coconut source)
    "renderTree",  #167 (line in Coconut source)
    "resize",  #168 (line in Coconut source)
    "sample",  #169 (line in Coconut source)
    "scale",  #170 (line in Coconut source)
    "seq",  #171 (line in Coconut source)
    "shrink",  #172 (line in Coconut source)
    "shuffle",  #173 (line in Coconut source)
    "shuffleSeq",  #174 (line in Coconut source)
    "sized",  #175 (line in Coconut source)
    "small",  #176 (line in Coconut source)
    "string",  #177 (line in Coconut source)
    "subsequence",  #178 (line in Coconut source)
    "subset",  #179 (line in Coconut source)
    "subterm",  #180 (line in Coconut source)
    "subterm2",  #181 (line in Coconut source)
    "subterm3",  #182 (line in Coconut source)
    "subtermList",  #183 (line in Coconut source)
    "subtermM",  #184 (line in Coconut source)
    "subtermM2",  #185 (line in Coconut source)
    "subtermM3",  #186 (line in Coconut source)
    "text",  #187 (line in Coconut source)
    "unicode",  #188 (line in Coconut source)
    "unicodeAll",  #189 (line in Coconut source)
    "upper",  #190 (line in Coconut source)
    "utf8",  #191 (line in Coconut source)
    "int",  #192 (line in Coconut source)
    "int8",  #193 (line in Coconut source)
    "int16",  #194 (line in Coconut source)
    "int32",  #195 (line in Coconut source)
    "int64",  #196 (line in Coconut source)
    "word",  #197 (line in Coconut source)
    "word8",  #198 (line in Coconut source)
    "word16",  #199 (line in Coconut source)
    "word32",  #200 (line in Coconut source)
    "word64",  #201 (line in Coconut source)
    "filterT",  #202 (line in Coconut source)
    "mapMaybeT",  #203 (line in Coconut source)
    "justT",  #204 (line in Coconut source)
    "float",  #205 (line in Coconut source)
    "double"]  #206 (line in Coconut source)
