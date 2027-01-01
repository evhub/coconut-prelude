#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd1c6f0a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_env.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Env and Env.Generic, many of which are from envparse's own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import dataclasses  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)


from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import either  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.Monoid import Sum  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #12 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Env")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Env import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Env import _coconut_op_U3c_U3d_U3c  #14 (line in Coconut source)
from prelude.Env import _coconut_op_U3e_U3d_U3e  #14 (line in Coconut source)
from prelude.Env import _coconut_op_U3c_U3e  #14 (line in Coconut source)
from prelude.Env import _coconut_op_U3c_U7c_U3e  #14 (line in Coconut source)
from prelude.Env.Generic import Help  #15 (line in Coconut source)
from prelude.Env.Generic import field  #15 (line in Coconut source)
from prelude.Env.Generic import record  #15 (line in Coconut source)
from prelude.tests.helpers import raised  #16 (line in Coconut source)


ENV = {  #19 (line in Coconut source)
    "foo": "bar",  #20 (line in Coconut source)
    "spec_foo": "totally-not-bar",  #21 (line in Coconut source)
    "prepromorphism": "zygohistomorphic",  #22 (line in Coconut source)
    "qux": "quux",  #23 (line in Coconut source)
    "num": "4",  #24 (line in Coconut source)
    "num2": "7",  #25 (line in Coconut source)
    "yep": "!",  #26 (line in Coconut source)
    "empty": ""}  #27 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def p(parser: T.Any) -> T.Any:  #31 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(None), ident, parsePure(parser, ENV))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(p)  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def greater_than_5(s: str) -> Either[T.Any, int]:  #34 (line in Coconut source)
    if s.isdigit() and int(s) > 5:  #35 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(s))  #35 (line in Coconut source)
    return _coconut_tail_call_of(Left)(UnreadError("fail"))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(greater_than_5)  #34 (line in Coconut source)


def test_parsing():  #38 (line in Coconut source)
    assert parsePure((asTypeOf)(pure(()), switch("x")), ENV) == Right(())  #39 (line in Coconut source)
    assert parsePure((asTypeOf)(empty, switch("x")), ENV) == Left([])  #40 (line in Coconut source)
    assert parsePure(var(str_, "xyzzy"), ENV) == Left([("xyzzy", UnsetError()),])  #41 (line in Coconut source)
    assert p(var(str_, "foo")) == "bar"  #42 (line in Coconut source)
    assert p(liftA2(lambda a, b: (a, b), var(str_, "foo"), var(str_, "qux"))) == (  #43 (line in Coconut source)
        "bar",  #44 (line in Coconut source)
        "quux")  #45 (line in Coconut source)
    assert [p(flag(4, 7, name)) for name in ["foo", "empty", "xyzzy"]] == [7, 4, 4]  #47 (line in Coconut source)
    assert [p(switch(name)) for name in ["foo", "empty", "xyzzy"]] == [  #48 (line in Coconut source)
        True,  #49 (line in Coconut source)
        False,  #50 (line in Coconut source)
        False]  #51 (line in Coconut source)



def test_readers():  #55 (line in Coconut source)
    assert p(var(auto(int), "num")) == 4  #56 (line in Coconut source)
    assert [p(var(greater_than_5, name)) for name in ["num", "num2"]] == [None, 7]  #57 (line in Coconut source)
    assert parsePure(var((_coconut_op_U3c_U3d_U3c)(str_, nonempty), "empty"), ENV) == Left(  #58 (line in Coconut source)
        [("empty", EmptyError()),])  #59 (line in Coconut source)
    assert parsePure(var((_coconut_op_U3e_U3d_U3e)(nonempty, auto(int)), "num"), ENV) == Right(4)  #61 (line in Coconut source)
    assert parsePure(var(auto(int), "foo", def_(4)), ENV) == Left(  #62 (line in Coconut source)
        [("foo", UnreadError('"bar"')),])  #63 (line in Coconut source)
    assert char("a") == Right("a")  #65 (line in Coconut source)
    assert char("ab") == Left(UnreadError("must be a one-character string"))  #66 (line in Coconut source)
    assert [splitOn(":")(s) for s in ["", "a", "a:b:", ":"]] == [  #67 (line in Coconut source)
        Right([]), Right(["a",]), Right(["a", "b", ""]), Right(["", ""])]  #68 (line in Coconut source)
    assert eitherReader(lambda _: Left("no"))("a") == Left(UnreadError('no: "a"'))  #70 (line in Coconut source)
    assert eitherReader(lambda s: Right(s * 2))("a") == Right("aa")  #71 (line in Coconut source)



def test_alternatives_and_mods():  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def one(n: int, name: str, mod: T.Any=help("a number")) -> T.Any:  #75 (line in Coconut source)
        return _coconut_tail_call_of(var)((lambda _: Right(n)), name, mod)  #76 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one, None, lambda: {"int": lambda: int, "str": lambda: str, "T": lambda: T})  #75 (line in Coconut source)


    assert p(asum([one(1, "nope"), one(2, "still-nope"), one(3, "yep")])) == 3  #78 (line in Coconut source)
    assert p(asum([one(1, "nope"), one(2, "still-nope", def_(4)), one(3, "yep")])) == 4  #79 (line in Coconut source)
    assert p(optional(var(auto(int), "foo"))) == nothing  #80 (line in Coconut source)
    assert p(optional(var(auto(int), "num"))) == Just(4)  #81 (line in Coconut source)
    assert p(one(1, "never", (_coconut_op_U3c_U3e)(def_(4), def_(7)))) == 7  #82 (line in Coconut source)
    assert p(prefixed("spec_", var(str_, "foo"))) == "totally-not-bar"  #83 (line in Coconut source)
    assert (  #84 (line in Coconut source)
        p(prefixed("pre", prefixed("pro", var(str_, "morphism")))) == "zygohistomorphic")  #85 (line in Coconut source)
    # (the first alternative's errors are the ones that are reported)
    assert parsePure((_coconut_op_U3c_U7c_U3e)(one(1, "a"), one(2, "b")), {}) == Left([("a", UnsetError()),])  #88 (line in Coconut source)



def test_unless_unset():  #91 (line in Coconut source)
    both = unlessUnset(  #92 (line in Coconut source)
        (0, 0), liftA2(lambda a, b: (a, b), var(auto(int), "a"), var(auto(int), "b")))  #93 (line in Coconut source)
    assert parsePure(both, {}) == Right((0, 0))  #95 (line in Coconut source)
    assert parsePure(both, {"a": "1", "b": "2"}) == Right((1, 2))  #96 (line in Coconut source)
    assert parsePure(prefixed("x", both), {"xa": "1"}) == Left([("xb", UnsetError()),])  #97 (line in Coconut source)



@_coconut_tco  #100 (line in Coconut source)
def hello() -> T.Any:  #100 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(  #101 (line in Coconut source)
        lambda name, quiet: (name, quiet),  #102 (line in Coconut source)
        var((_coconut_op_U3c_U3d_U3c)(str_, nonempty), "NAME", help("Target for the greeting")),  #103 (line in Coconut source)
        switch("QUIET", help("Whether to actually print the greeting")))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hello)  #100 (line in Coconut source)


def test_help():  #108 (line in Coconut source)
    result = unIO(  #109 (line in Coconut source)
        parseOr(  #110 (line in Coconut source)
            IO.__pure__, header("envparse example"), prefixed("HELLO_TEST_", hello())))  #111 (line in Coconut source)
    assert result == Left("""envparse example

Available environment variables:

  HELLO_TEST_NAME        Target for the greeting
  HELLO_TEST_QUIET       Whether to actually print the greeting

Parsing errors:

  HELLO_TEST_NAME is unset""")  #123 (line in Coconut source)
    parser = asum([  #124 (line in Coconut source)
        var(  #125 (line in Coconut source)
            auto(int),  #126 (line in Coconut source)
            "A_NAME_THATS_MUCH_TOO_LONG", (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #127 (line in Coconut source)
            help("one two three four"), def_(3)), showDef)),  #128 (line in Coconut source)
        var(auto(int), "PLAIN"),  #130 (line in Coconut source)
        var(auto(int), "BLANK", help("")),  #131 (line in Coconut source)
        var(auto(int), "LONG", help("a" * 12))])  #132 (line in Coconut source)
    assert helpDoc(parser, 35) == """Available environment variables:

  A_NAME_THATS_MUCH_TOO_LONG
                         one two
                         three four
                         (default:
                         3)
  BLANK
  LONG                   aaaaaaaaaa
                         aa
  PLAIN"""  #144 (line in Coconut source)



class NonPositive(_coconut.NamedTuple("NonPositive", [("n", 'int')])):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('n',)  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        n: int  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def positive(n: int) -> Either[T.Any, int]:  #150 (line in Coconut source)
    if n > 0:  #150 (line in Coconut source)
        return _coconut_tail_call_of(Right)(n)  #150 (line in Coconut source)
    return _coconut_tail_call_of(Left)(NonPositive(n))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(positive)  #150 (line in Coconut source)


def test_errors_of_your_own(monkeypatch):  #153 (line in Coconut source)
    monkeypatch.setenv("PRELUDE_COUNT", "0")  #154 (line in Coconut source)
    monkeypatch.setenv("PRELUDE_BLANK", "")  #155 (line in Coconut source)
    parser = liftA2(  #156 (line in Coconut source)
        lambda n, s: (n, s),  #157 (line in Coconut source)
        var((_coconut_op_U3c_U3d_U3c)(positive, auto(int)), "PRELUDE_COUNT"),  #158 (line in Coconut source)
        var(nonempty, "PRELUDE_BLANK"))  #159 (line in Coconut source)

    if TYPE_CHECKING:  #162 (line in Coconut source)
        @_coconut_tco  #162 (line in Coconut source)
        def handler(name: str, err: T.Any) -> Maybe[str]:  #162 (line in Coconut source)

            if _coconut.isinstance(err, NonPositive):  #164 (line in Coconut source)
                n = err.n  #164 (line in Coconut source)
                return Just(f"  {name} must be > 0, but is {n}")  #164 (line in Coconut source)
            return defaultErrorHandler(name, err)  #165 (line in Coconut source)

    else:  #162 (line in Coconut source)
        @_coconut_tco  #162 (line in Coconut source)
        @_coconut_match_params('0 name, err', {"name": 'str', "err": 'T.Any', "return": 'Maybe[str]'}, closure={"str": lambda: str, "T": lambda: T, "Maybe": lambda: Maybe})  #162 (line in Coconut source)
        def handler(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #162 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
            if not _coconut_match_check_0:  #164 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #164 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #164 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, NonPositive if TYPE_CHECKING or _coconut_type(NonPositive) is _coconut_type else _coconut_checkable(NonPositive)):  #164 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NonPositive and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, NonPositive, 'NonPositive', 1)  #164 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #164 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_1[0]  #164 (line in Coconut source)
                            if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                _coconut_match_check_0 = True  #164 (line in Coconut source)
                if _coconut_match_check_0:  #164 (line in Coconut source)
                    name = _coconut_match_set_name_name  #164 (line in Coconut source)
                    n = _coconut_match_set_name_n  #164 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(f"  {name} must be > 0, but is {n}")  #164 (line in Coconut source)

            if not _coconut_match_check_0:  #165 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #165 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #165 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_2  #165 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_3  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_0 = True  #165 (line in Coconut source)
                if _coconut_match_check_0:  #165 (line in Coconut source)
                    name = _coconut_match_set_name_name  #165 (line in Coconut source)
                    err = _coconut_match_set_name_err  #165 (line in Coconut source)

                    return _coconut_tail_call_of(defaultErrorHandler)(name, err)  #165 (line in Coconut source)


            if _coconut_match_check_0 is False:  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)




    def errors(mod: T.Any) -> str:  #167 (line in Coconut source)
        return either(ident, repr, unIO(parseOr(IO.__pure__, mod, parser))).split("\n\n")[-1]  #168 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(errors, None, lambda: {"T": lambda: T, "str": lambda: str})  #167 (line in Coconut source)


    assert errors(handleError(handler)) == (  #170 (line in Coconut source)
        "  PRELUDE_BLANK is empty\n  PRELUDE_COUNT must be > 0, but is 0")  #171 (line in Coconut source)
    assert errors(ident) == "  PRELUDE_BLANK is empty\n  PRELUDE_COUNT: NonPositive 0"  #173 (line in Coconut source)
    assert errors(handleError(lambda _, _err: nothing)) == ""  #174 (line in Coconut source)
    shown = either(ident, repr, unIO(parseOr(  #175 (line in Coconut source)
        IO.__pure__, _coconut_base_compose(desc("a b " * 8), (footer("The end"), 0, False), (widthMax(3), 0, False)), parser)))  #176 (line in Coconut source)
    assert shown.startswith("a b a b a b a b a b a b a b a b\n\nAvailable")  #178 (line in Coconut source)
    assert "\n\nThe end\n\nParsing errors:" in shown, TYPE_CHECKING or _coconut_assert_msg('"\\n\\nThe end\\n\\nParsing errors:" in shown', 'shown', shown)  #179 (line in Coconut source)



def test_sensitive(monkeypatch, capsys):  #182 (line in Coconut source)
    monkeypatch.setenv("PRELUDE_FOO", "4")  #183 (line in Coconut source)
    monkeypatch.setenv("PRELUDE_BAR", "bar")  #184 (line in Coconut source)

    @_coconut_tco  #186 (line in Coconut source)
    def total() -> T.Any:  #186 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)((_coconut.operator.add),  #186 (line in Coconut source)
            var(auto(int), "PRELUDE_FOO"),  #188 (line in Coconut source)
            sensitive(var(auto(int), "PRELUDE_BAR")))  #189 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(total, None, lambda: {"T": lambda: T})  #186 (line in Coconut source)


    assert (isinstance)(raised(lambda: unIO(parse(header("hi"), total()))), SystemExit)  #192 (line in Coconut source)
    assert (  #193 (line in Coconut source)
        "PRELUDE_BAR has value \"bar\" that cannot be parsed" in capsys.readouterr().err)  #194 (line in Coconut source)
    assert os.environ["PRELUDE_BAR"] == "bar", TYPE_CHECKING or _coconut_assert_msg('os.environ["PRELUDE_BAR"] == "bar"', 'os.environ["PRELUDE_BAR"]', os.environ["PRELUDE_BAR"])  #196 (line in Coconut source)
    monkeypatch.setenv("PRELUDE_BAR", "7")  #197 (line in Coconut source)
    assert unIO(parse(header("hi"), total())) == 11  #198 (line in Coconut source)
    assert "PRELUDE_BAR" not in os.environ, TYPE_CHECKING or _coconut_assert_msg('"PRELUDE_BAR" not in os.environ', 'os.environ', os.environ)  #199 (line in Coconut source)
    assert os.environ["PRELUDE_FOO"] == "4", TYPE_CHECKING or _coconut_assert_msg('os.environ["PRELUDE_FOO"] == "4"', 'os.environ["PRELUDE_FOO"]', os.environ["PRELUDE_FOO"])  #200 (line in Coconut source)



class Qux(_coconut.NamedTuple("Qux", [("quxXyz", 'bool'), ("quxXyzZy", 'int')])):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('quxXyz', 'quxXyzZy')  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        quxXyz: bool  #203 (line in Coconut source)
        quxXyzZy: int  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (quxXyz, quxXyzZy,) = _coconut.data_field_getters(2)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('quxXyz', 'quxXyzZy'))  #203 (line in Coconut source)

class Database(_coconut.NamedTuple("Database", [("host", 'str'), ("port", 'int')])):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('host', 'port')  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        host: str  #205 (line in Coconut source)
        port: int  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    def __new__(cls, host: str, port: int=5432):  #205 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (host, port))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #205 (line in Coconut source)
        _field_defaults = {"port": __new__.__defaults__[0]}  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #205 (line in Coconut source)


class _coconut_union_Color(_coconut.union_base):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Blue]], ...]]'  #208 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #208 (line in Coconut source)
    else:  #208 (line in Coconut source)
        _coconut_union_variants = ('Red', 'Blue')  #208 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Color = _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #208 (line in Coconut source)
class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ()  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)

class Blue(_coconut_union_Color, _coconut.collections.namedtuple("Blue", ()), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ()  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)



if TYPE_CHECKING:  #208 (line in Coconut source)
    Color: _coconut.typing.TypeAlias = Red | Blue  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Red, Blue)  #208 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #208 (line in Coconut source)
    Color = _coconut_union_Color  #208 (line in Coconut source)

class App(_coconut.NamedTuple("App", [("name", '_coconut.typing.Union[T.Annotated[str, Help("What it\'s called")]]'), ("db", 'Database'), ("since", 'Day'), ("color", 'Color'), ("logs", 'Maybe[Database]'), ("limit", '_coconut.typing.Optional[int]'), ("total", 'Sum[int]'), ("class_", 'str')])):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('name', 'db', 'since', 'color', 'logs', 'limit', 'total', 'class_')  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        name: T.Annotated[str, Help("What it's called")]  #213 (line in Coconut source)
        db: Database  #213 (line in Coconut source)
        since: Day  #213 (line in Coconut source)
        color: Color  #213 (line in Coconut source)
        logs: Maybe[Database]  #213 (line in Coconut source)
        limit: _coconut.typing.Optional[int]  #213 (line in Coconut source)
        total: Sum[int]  #213 (line in Coconut source)
        class_: str  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, db, since, color, logs, limit, total, class_,) = _coconut.data_field_getters(8)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    def __new__(cls,  #213 (line in Coconut source)
        name: T.Annotated[str, Help("What it's called")],  #214 (line in Coconut source)
        db: Database,  #215 (line in Coconut source)
        since: Day=fromGregorian(2020, 1, 1),  #216 (line in Coconut source)
        color: Color=Red(),  #217 (line in Coconut source)
        logs: Maybe[Database]=nothing,  #218 (line in Coconut source)
        limit: _coconut.typing.Optional[int]=None,  #219 (line in Coconut source)
        total: Sum[int]=Sum(0),  #220 (line in Coconut source)
        class_: str="a"):  #221 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, db, since, color, logs, limit, total, class_))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3], 6: __new__.__defaults__[4], 7: __new__.__defaults__[5]}  #213 (line in Coconut source)
        _field_defaults = {"since": __new__.__defaults__[0], "color": __new__.__defaults__[1], "logs": __new__.__defaults__[2], "limit": __new__.__defaults__[3], "total": __new__.__defaults__[4], "class_": __new__.__defaults__[5]}  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'db', 'since', 'color', 'logs', 'limit', 'total', 'class_'))  #213 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #225 (line in Coconut source)
@dataclasses.dataclass  #225 (line in Coconut source)
class Point(_coconut.typing.Generic[_coconut_typevar_A_0]):  #226 (line in Coconut source)
    x: _coconut_typevar_A_0  #227 (line in Coconut source)
    tags: T.List[int] = dataclasses.field(default_factory=list)  #228 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #228 (line in Coconut source)

class Celsius(_coconut.NamedTuple("Celsius", [("degrees", 'float')])):  #231 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('degrees',)  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        degrees: float  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (degrees,) = _coconut.data_field_getters(1)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)

    @staticmethod  #232 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def __envField__(name: str, mod: Mod) -> Parser[Celsius]:  #233 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(Celsius, var(auto(float), name + "_C", mod))  #234 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('degrees',))  #234 (line in Coconut source)

class _coconut_union_Login(_coconut.union_base):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    if TYPE_CHECKING:  #237 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Token], _coconut.typing.Type[Password]], ...]]'  #237 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Login]]'  #237 (line in Coconut source)
    else:  #237 (line in Coconut source)
        _coconut_union_variants = ('Token', 'Password')  #237 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Login = _coconut.class_named(_coconut_py_str('Login'))(_coconut_union_Login)  #237 (line in Coconut source)
class Token(_coconut_union_Login, _coconut.NamedTuple("Token", [("token", 'str')]), _coconut.union_variant):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('token',)  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        token: str  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (token,) = _coconut.data_field_getters(1)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('token',))  #238 (line in Coconut source)
class Password(_coconut_union_Login, _coconut.NamedTuple("Password", [("user", 'str'), ("password", 'str')]), _coconut.union_variant):  #239 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('user', 'password')  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        user: str  #239 (line in Coconut source)
        password: str  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user, password,) = _coconut.data_field_getters(2)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user', 'password'))  #239 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    Login: _coconut.typing.TypeAlias = Token | Password  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    _coconut_union_Login.__union_variants__ = (Token, Password)  #237 (line in Coconut source)
    _coconut_union_Login.__union__ = _coconut_union_Login  #237 (line in Coconut source)
    Login = _coconut_union_Login  #237 (line in Coconut source)

def test_generic():  #242 (line in Coconut source)
    assert parsePure(record(Qux), {"XYZ": "1", "XYZ_ZY": "7"}) == Right(Qux(True, 7))  #243 (line in Coconut source)
    small = {"NAME": "x", "DB_HOST": "h"}  #244 (line in Coconut source)
    assert parsePure(record(App), small) == Right(App("x", Database("h")))  #245 (line in Coconut source)
    everything = {  #246 (line in Coconut source)
        **small,  #247 (line in Coconut source)
        "DB_PORT": "1",  #248 (line in Coconut source)
        "SINCE": "2021-02-03",  #249 (line in Coconut source)
        "COLOR": "blue",  #250 (line in Coconut source)
        "LOGS_HOST": "l",  #251 (line in Coconut source)
        "LIMIT": "3", "TOTAL": "4", "CLASS": "b"}  #252 (line in Coconut source)
    assert parsePure(record(App), everything) == Right(App(  #254 (line in Coconut source)
        "x",  #255 (line in Coconut source)
        Database("h", 1),  #256 (line in Coconut source)
        fromGregorian(2021, 2, 3),  #257 (line in Coconut source)
        Blue(),  #258 (line in Coconut source)
        Just(Database("l")),  #259 (line in Coconut source)
        3,  #260 (line in Coconut source)
        Sum(4),  #261 (line in Coconut source)
        "b"))  #262 (line in Coconut source)
    assert parsePure(record(App), {"DB_PORT": "a", "COLOR": "pink", "LOGS_PORT": "1", "LIMIT": "x"}) == Left([  #264 (line in Coconut source)
        ("NAME", UnsetError()),  #265 (line in Coconut source)
        ("DB_HOST", UnsetError()),  #266 (line in Coconut source)
        ("DB_PORT", UnreadError('"a"')),  #267 (line in Coconut source)
        ("COLOR", UnreadError('"pink"')),  #268 (line in Coconut source)
        ("LOGS_HOST", UnsetError()),  #269 (line in Coconut source)
        ("LIMIT", UnreadError('"x"'))])  #270 (line in Coconut source)
    assert "  NAME                   What it's called\n" in helpDoc(record(App))  #272 (line in Coconut source)



def test_generic_types():  #275 (line in Coconut source)
    assert parsePure(record(Point[int]), {"X": "3"}) == Right(Point(3))  #276 (line in Coconut source)
    assert parsePure(record(Point[str]), {"X": "3", "TAGS": "[1,2]"}) == Right(  #277 (line in Coconut source)
        Point("3", [1, 2]))  #278 (line in Coconut source)
    assert parsePure(field(Celsius, "TEMP"), {"TEMP_C": "1.5"}) == Right(Celsius(1.5))  #280 (line in Coconut source)
    assert parsePure(record(Login), {"USER": "u", "PASSWORD": "p"}) == Right(  #281 (line in Coconut source)
        Password("u", "p"))  #282 (line in Coconut source)
    assert parsePure(record(Login), {"TOKEN": "t"}) == Right(Token("t"))  #284 (line in Coconut source)
    assert (isinstance)(raised(lambda: record(int)), TypeError)  #285 (line in Coconut source)
