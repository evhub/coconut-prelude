#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c6d9fe

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/PackageDescription/Quirks.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.PackageDescription.Quirks: changes to files that were on Hackage
before anything checked them, and that couldn't be read otherwise.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import hashlib  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

#: by the MD5 hash of each file, what its hash is after replacing some of its
#: text; what replaces it is None if everything from there on is left out
_PATCHES: T.Dict[str, (_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, _coconut.typing.Optional[bytes]])]])] = {  #11 (line in Coconut source)
    "dd76c65dfddaaa738f336b568e127831": (  #12 (line in Coconut source)
        "98c5ed065ca1964abfbafa37f2cfbfab",  #13 (line in Coconut source)
        [(b"  other-modules:\n      .\n", b""),]),  #14 (line in Coconut source)
    "6006291a8f214ece7d9ab5dcb637a5c3": (  #16 (line in Coconut source)
        "ec220dcc8a00f27ca5bea530fd6c1910",  #17 (line in Coconut source)
        [(b"Other modules:", b"-- "),]),  #18 (line in Coconut source)
    "f04481fc8441ab51855f1aa0f8550458": (  #20 (line in Coconut source)
        "ef67ac6fb76ca2faf4aa20697ed66889",  #21 (line in Coconut source)
        [(b"Other modules:", b"-- "),]),  #22 (line in Coconut source)
    "91c0babcac04dd3ae3ee2bb1fa0bd64b": (  #24 (line in Coconut source)
        "bc35f486fef9cf2bf867d73e12df13be",  #25 (line in Coconut source)
        [(b"Other modules:", b"-- "),]),  #26 (line in Coconut source)
    "fd9cf2ddd63bcfd4381d89165a98fca3": (  #28 (line in Coconut source)
        "9e24163ecad97ffb3bb8750a5516e854",  #29 (line in Coconut source)
        [(b" default- extensions:", b"unknown-section"),]),  #30 (line in Coconut source)
    "5287232ffbd7b691eaff62b1b5455c2e": (  #32 (line in Coconut source)
        "c2c56e4f7e19a973c29fe1baf78dd450",  #33 (line in Coconut source)
        [(b"\x7f", b""),]),  #34 (line in Coconut source)
    "95c127f3d330654f122c7e1be7946d5c": (  #36 (line in Coconut source)
        "15baa3782de374a0bd5e90117a02ddf9",  #37 (line in Coconut source)
        [(b"\x7f", b""),]),  #38 (line in Coconut source)
    "a4f3e2029ea6cbe939999afd1b2f28af": (  #40 (line in Coconut source)
        "4f89e823849c0607f27fda365ec0835d",  #41 (line in Coconut source)
        [(b"{-", None),]),  #42 (line in Coconut source)
    "26e9d54b4b97a36b864e315eb592755e": (  #44 (line in Coconut source)
        "886cf947f5364109b1cdbfb920ad3589", [  #45 (line in Coconut source)
            (b"Test-Suite test-list-ops:", b"Test-Suite \"test-list-ops:\""),  #47 (line in Coconut source)
            (b"Test-Suite test-unify:", b"Test-Suite \"test-unify:\"")]),  #48 (line in Coconut source)
    "7eb532c6dadd44a11dea7b7c0d9cb674": (  #51 (line in Coconut source)
        "19a55f8211a75ab03fcea17bed62d029", [  #52 (line in Coconut source)
            (b"Test-Suite test-list-ops:", b"Test-Suite \"test-list-ops:\""),  #54 (line in Coconut source)
            (b"Test-Suite test-unify:", b"Test-Suite \"test-unify:\"")]),  #55 (line in Coconut source)
    "555941f32e58fe2a2a8f78c4d42cd502": (  #58 (line in Coconut source)
        "7ea1e4eb98fd4e64d8e7dd349b7a8884",  #59 (line in Coconut source)
        [(b"test-suite metric-tests:", b"test-suite \"metric-tests:\""),]),  #60 (line in Coconut source)
    "4063e6f1f50ffe2e6d11e73784d96987": (  #62 (line in Coconut source)
        "4d3f31aea567a1ef0c1e383d1ec6c7af",  #63 (line in Coconut source)
        [(b"test-suite metric-tests:", b"test-suite \"metric-tests:\""),]),  #64 (line in Coconut source)
    "925cbac26035876e0368389bfd517347": (  #66 (line in Coconut source)
        "47bf0259f1c240e86492d76bb19ec369", [  #67 (line in Coconut source)
            (b"impl(ghc >= 7.6):", b"erroneous-section"),  #69 (line in Coconut source)
            (b"impl(ghc >= 7.4):", b"erroneous-section")]),  #70 (line in Coconut source)
    "6c4bc2a2bb5dac5f95fb69a1b1bc3c86": (  #73 (line in Coconut source)
        "171d867ee25dd359e0fdf038404b17bd",  #74 (line in Coconut source)
        [(b"build depends:", b"--"),]),  #75 (line in Coconut source)
    "3d1b70d2aa75c16dd59d97c209d5681a": (  #77 (line in Coconut source)
        "8dd0c7e21870d4c74073889a7ae8794d",  #78 (line in Coconut source)
        [(b"other modules:", b"--"),]),  #79 (line in Coconut source)
    "76ef2edebb7c9e61fe2dd056ed3afc19": (  #81 (line in Coconut source)
        "9668562a268f8e05de695a48cb9f33df",  #82 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #83 (line in Coconut source)
    "49097db512a0c9f39686f520dd3723f8": (  #85 (line in Coconut source)
        "29f3b0e8185d4255b9e811142a0b803c",  #86 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #87 (line in Coconut source)
    "00c0a3319837991d4cb220094064ddb1": (  #89 (line in Coconut source)
        "1847eff2ec94916977727a7b02eb420d",  #90 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #91 (line in Coconut source)
    "5e9bbd387b54ca5cd40963973a5205e9": (  #93 (line in Coconut source)
        "daaea83295b653c0d7b23c92c6595d9f",  #94 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #95 (line in Coconut source)
    "73533acf82684d4802cb399c5c4e09b7": (  #97 (line in Coconut source)
        "8eb5e8b5b2d1bb183abae5f0fb807316",  #98 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #99 (line in Coconut source)
    "614c08b4e3171ec3a0dea58890933104": (  #101 (line in Coconut source)
        "5577fff442d39d1d591782f1c222dc27",  #102 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #103 (line in Coconut source)
    "1cd274cddacab6d9e694e8a64c1e6b2b": (  #105 (line in Coconut source)
        "939611048906e89a495afa5a8e871738",  #106 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #107 (line in Coconut source)
    "a473bafaf8ed08aba5edf500bb60ea2e": (  #109 (line in Coconut source)
        "be2a5e8e07d28ee9b9bbd6526bfe8b96",  #110 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #111 (line in Coconut source)
    "bdfdcc06038f74e4004600bccd095f02": (  #113 (line in Coconut source)
        "9b48a51e81b0bb487411388255f2a566",  #114 (line in Coconut source)
        [(b"&&!", b"&& !"),]),  #115 (line in Coconut source)
    "5fe7d5b2a340ef48d5bd98f4f4e2778d": (  #117 (line in Coconut source)
        "e5b26da09aba5f20e1a8771590be95ad",  #118 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #119 (line in Coconut source)
    "c6be5ea37abfe4158b359eb49b205421": (  #121 (line in Coconut source)
        "6e75742134b1e8e8b84bd42d0c9c19ba",  #122 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #123 (line in Coconut source)
    "34dc909d52e0623895d33074fe2b7e6d": (  #125 (line in Coconut source)
        "0fa4bacb6375393ca7c282376a3fc705",  #126 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #127 (line in Coconut source)
    "c058a86cb59a1986ad313df7c594203b": (  #129 (line in Coconut source)
        "410d4a84df32c9676f354c7201cba589",  #130 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #131 (line in Coconut source)
    "e10a7d801867688bd86c50d43c82657b": (  #133 (line in Coconut source)
        "d1d773b8881cbca7250037dc8b71cc6f",  #134 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #135 (line in Coconut source)
    "e646ac35ee3dc624383edc5ec98842a1": (  #137 (line in Coconut source)
        "31a56924034666499f57e6a8d36f3881",  #138 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #139 (line in Coconut source)
    "815bea1c3e893f6e1244c43323724b5f": (  #141 (line in Coconut source)
        "3485b3b51896d6b5afbabc8808d4879b",  #142 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #143 (line in Coconut source)
    "235869b28a5c92b91c95a3fddd0d5298": (  #145 (line in Coconut source)
        "702946a4e678da640888f313490a70fb",  #146 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #147 (line in Coconut source)
    "1faca5302af8dfdface2200b88c6a658": (  #149 (line in Coconut source)
        "f06de6e5f6d18500ee527055deac380d",  #150 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #151 (line in Coconut source)
    "b3226381a5c8d21999bea513fbf8fe1e": (  #153 (line in Coconut source)
        "b7d3e761206eb8c840b6850797d82996",  #154 (line in Coconut source)
        [(b"flag(llvm-fast)", b"False"),]),  #155 (line in Coconut source)
    "abe6acb775b44a54f1ab834894a2eb1f": (  #157 (line in Coconut source)
        "2fe8ffc90f9e8542c3b7851bc6fc5278",  #158 (line in Coconut source)
        [(b"flag(sse42)", b"False"),]),  #159 (line in Coconut source)
    "5f58fe271203a97cc9f8445a7dcf4bfc": (  #161 (line in Coconut source)
        "ad357e86bfe9f6c7cc28494f12a6d59a",  #162 (line in Coconut source)
        [(b"flag(sse42)", b"False"),]),  #163 (line in Coconut source)
    "7562bd095ebb72962cce12e1bea2ba25": (  #165 (line in Coconut source)
        "c8d18d5e8a7bf819f30f7c37b959f9ab",  #166 (line in Coconut source)
        [(b"0.2017.02.26", b"0.2017.2.26"),]),  #167 (line in Coconut source)
    "141fe653145ffa81a2f451615e61a39c": (  #169 (line in Coconut source)
        "e77a6c0635f39a453b0843c3a4cafc96",  #170 (line in Coconut source)
        [(b"0.2017.05.01", b"0.2017.5.1"),]),  #171 (line in Coconut source)
    "042009f71f9e4b19f06653cf9b9d9c00": (  #173 (line in Coconut source)
        "08cf4e3110ea71a0185d1467f9317e4e",  #174 (line in Coconut source)
        [(b"0.2017.05.02", b"0.2017.5.2"),]),  #175 (line in Coconut source)
    "335178c5ed248d3536b8497e6845e530": (  #177 (line in Coconut source)
        "c711fe80329f135ae368304d783836d8",  #178 (line in Coconut source)
        [(b"0.2017.5.02", b"0.2017.5.2"),]),  #179 (line in Coconut source)
    "ee3de4d3ebc68b273badea07a42cac39": (  #181 (line in Coconut source)
        "ac1d98c61052d9896b117cd15b4afd7e",  #182 (line in Coconut source)
        [(b"0.2017.02.18", b"0.2017.2.18"),]),  #183 (line in Coconut source)
    "9c359d852f0b0d035f4fb1c2eb822810": (  #185 (line in Coconut source)
        "a8c058e0e3813c6a493f470a9d17364d",  #186 (line in Coconut source)
        [(b"1.2.03.0", b"1.2.3.0"),]),  #187 (line in Coconut source)
    "7fe67f96ceaec2670c6628b7437a2c1c": (  #189 (line in Coconut source)
        "8b0ecb1cc737517b195f8e966829ab93",  #190 (line in Coconut source)
        [(b"1.2.03.0", b"1.2.3.0"),]),  #191 (line in Coconut source)
    "89637669c71f627852fec4b6e40d8fa6": (  #193 (line in Coconut source)
        "a6a319ab7ecc3ae6737bc9bcaa4b63df",  #194 (line in Coconut source)
        [(b"1.2.03.0", b"1.2.3.0"),]),  #195 (line in Coconut source)
    "b02c7af973eaa2271a661fe3fefe65ff": (  #197 (line in Coconut source)
        "d62d9218636b49c91fb4ee2dd01f92f0",  #198 (line in Coconut source)
        [(b"1.2.03.0", b"1.2.3.0"),]),  #199 (line in Coconut source)
    "f621af4c72ed375d9f8215632e481fba": (  #201 (line in Coconut source)
        "84bf56197f02764cdd6e4ba447fce21c",  #202 (line in Coconut source)
        [(b"1000000000", b"100000000"),]),  #203 (line in Coconut source)
    "1503b8e06d892bf66ba307216b485fb5": (  #205 (line in Coconut source)
        "c36da4a5d743b1cfff927c718ca487cb",  #206 (line in Coconut source)
        [(b"9223372036854775807", b"5"),]),  #207 (line in Coconut source)
    "3e9b1f90498a69f3a262d8ab2b943dac": (  #209 (line in Coconut source)
        "a40b00f5c25df6dd4408398749afbbc4",  #210 (line in Coconut source)
        [(b"9223372036854775807", b"999"), (b"9223372036854775807", b"999")]),  #211 (line in Coconut source)
    "ad2314015488bb4bfa8c1a9b73e5a5e1": (  #213 (line in Coconut source)
        "e1edf596316cf59eda9f23f125c46345",  #214 (line in Coconut source)
        [(b"9223372036854775807", b"999"),]),  #215 (line in Coconut source)
    "7ffcf20ba0e0b894b5985d5fa7fc4227": (  #217 (line in Coconut source)
        "f26e135671d11fbeb77b8d1d49d20634",  #218 (line in Coconut source)
        [(b"\xf6", b"\xc3\xb6"),]),  #219 (line in Coconut source)
    "cb9677e55a5c6bf713cf7d7dd4ca3b55": (  #221 (line in Coconut source)
        "80223ba2d7d550315b346dc4f94858d6",  #222 (line in Coconut source)
        [(b"cabal-version:       2", b"cabal-version: 2.0"),]),  #223 (line in Coconut source)
    "654a5453500aa5678cbe884d34b36822": (  #225 (line in Coconut source)
        "12bbfc229557771931df53f9b9dfa62d",  #226 (line in Coconut source)
        [(b"cabal-version:       2", b"cabal-version: 2.0"),]),  #227 (line in Coconut source)
    "f7321ce9fd54c55329b4f2b864c5f9d7": (  #229 (line in Coconut source)
        "2fd27fdf9480e134ad16c19e721a1b5a",  #230 (line in Coconut source)
        [(b"cabal-version:  2", b"cabal-version: 2.0"),]),  #231 (line in Coconut source)
    "2b323327dd3ef4bba651e107ccac410b": (  #233 (line in Coconut source)
        "5ffc1b28d862bca45be3e6c65561aa50",  #234 (line in Coconut source)
        [(b"\"\"", b"."),]),  #235 (line in Coconut source)
    "ae662ede54b9afaaf3b913407db727dd": (  #237 (line in Coconut source)
        "da83e7ad0a344fea9280370898f79c0c",  #238 (line in Coconut source)
        [(b"\"\"", b"."),]),  #239 (line in Coconut source)
    "7f0e8419e7b61a45cd922ee0b34fe702": (  #241 (line in Coconut source)
        "6aade64a5bb9c363d580a03ab7034580",  #242 (line in Coconut source)
        [(b"/home/palo/dev/haskell-workspace/playground/reheat/gpl-3.0.txt", b""),]),  #243 (line in Coconut source)
    "296aafef8a70e42da2c30f7c82ee1d19": (  #245 (line in Coconut source)
        "a75852d61d776bf5c289b81e96f9e9c2",  #246 (line in Coconut source)
        [(b"/home/palo/dev/haskell-workspace/playground/reheat/gpl-3.0.txt", b""),])}  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #11 (line in Coconut source)


def patchQuirks(source: bytes) -> (_coconut.typing.Tuple[bool, bytes]):  #252 (line in Coconut source)
    """
    patchQuirks :: ByteString -> (Bool, ByteString)
    -- a file as it should have been, and whether that's different
    """  #256 (line in Coconut source)
    known = _PATCHES.get(hashlib.md5(source).hexdigest())  #257 (line in Coconut source)
    if known is None:  #258 (line in Coconut source)
        return (False, source)  #259 (line in Coconut source)
    after, changes = known  #260 (line in Coconut source)
    patched = reduce(_replaced, changes, source)  #261 (line in Coconut source)
    return (  #262 (line in Coconut source)
        (True, patched)  #263 (line in Coconut source)
        if hashlib.md5(patched).hexdigest() == after  #264 (line in Coconut source)
        else (False, source))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patchQuirks)  #252 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _replaced(source: bytes, change: (_coconut.typing.Tuple[bytes, _coconut.typing.Optional[bytes]])) -> bytes:  #269 (line in Coconut source)
    if change[1] is None:  #270 (line in Coconut source)
        return source.partition(change[0])[0]  #270 (line in Coconut source)
    return _coconut_tail_call_of(source.replace)(  #270 (line in Coconut source)
        change[0], change[1], 1)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #269 (line in Coconut source)


__all__ = [  #275 (line in Coconut source)
    "patchQuirks",]  #276 (line in Coconut source)
